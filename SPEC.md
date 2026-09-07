# Vulkan GUI Silver (`gui.qs`)

> A modern, rounded, custom-drawn GUI controls library written in **Silver
> only**, rendered with `vulkan.qs` (`vulkan-silver`) draw calls, shipped as
> a QuickSilver library **`gui.qs`**. Same modern look on every OS by
> default -- never OS-native common controls.

If you are an AI reading this: this file is the contract. It tells you what
is built, what you are forbidden from doing, and exactly how the result plugs
into the Silver toolchain. Normative keywords (MUST / MUST NOT / SHOULD)
apply to every implementation step.

## 0. How to read this spec (prerequisites)

Read in this order before writing any code:

1. `SPEC.md` (repo root) -- language contract. Silver source (`.sr`) is the
   single source of truth. NOTE: union types (`<A | B>`) and explicit-value
   enums are documented there but NOT implemented in silverc-rs (see
   `vulkan-silver/SPEC.md` S10.1-S10.2). This spec never uses them.
2. `FORBIDDEN.md` -- hard constraints. Summary: **no C/C++ source anywhere**,
   **no shells or scripts**, every OS feature is Silver + emitted x86-64
   calling native exports directly. Python is test tooling only; Rust exists
   only in `silverc-rs/`.
3. `DOCS/261. native modules.md` -- the ONLY native bridge: a `.srp`
   `nativeModules` entry mapping one logical module to its per-OS library
   file. Nothing GUI-specific exists in either compiler.
4. `DOCS/226. qs lib files.md` + `DOCS/227. spinners library.md` -- what a
   `.qs` library is, how to produce one (`type: quicksilver`), how to consume
   one (`.srp` `imports` + `import` in code), how to inspect one.
5. `DOCS/259. anonymous function parameters.md` -- the ONLY event mechanism:
   function-typed values are **`void ()`-only** (zero arguments). Every event
   handler in this library is a `void ()` callback. There are no
   `onChange(bool)` / `onClick(x, y)` payload signatures.
6. `DOCS/260. preprocessor.md` -- `#on WINDOWS` / `#on LINUX` / `#off`
   regions. Rule (from `vulkan-silver` S10.8): `#on` markers are FORBIDDEN in
   `.qs` bundle sources (bundles lex raw, never preprocessed -- one marker
   breaks every consumer build). OS differences live in preprocessed consumer
   sources or in per-OS DATA constants, never in library `#on` regions.
7. `REQUIRED_CODE_STYLE.md` -- `i++` loops, never `i = i + 1` / `i += 1`;
   whole-string checks, not per-char chains.
8. `memory safety/MEMORY_SAFETY.md` + `MEMORY_GUARD.md` -- all code MUST be
   memory-safe. Oversized read buffers are fine and preferred over exact
   fits. No `unsafe` exists.
9. `vulkan-silver/SPEC.md` + `vulkan-silver/references/EXPORTS.md` -- the
   rendering substrate. The GUI library MUST render through the `vulkan.qs`
   public API (Instance/Device/text/texture/draw surface), never by adding
   its own `vk*` grants. Read S10 before writing code (string-index
   bind-to-local, `double`/IEEE754 notes, `void()`-only indirect calls,
   `fs.entries`+`fs.isDir` walking, no `os.name()` branching).
10. `DOCS/189. gui.md` + `DOCS/248. window gui.md` -- the public model this
    library replaces: custom-drawn widgets, centered/DPI-aware windows,
    event-loop ownership. This library keeps the `import * from gui;` shape
    so those examples keep working.

## 1. Goal and non-goals

**Goal:** a Silver-importable `gui` module with a complete modern control
set, rendered entirely with `vulkan.qs` draw calls (textured quads,
`drawText` / `drawAtlasText`, solid/rounded fills), usable from one line:

```silver
import * from gui;

void main() {
    GuiApp app = new GuiApp();
    GuiWindow win = new GuiWindow("main", "Silver App", 800, 600);
    GuiView home = new GuiView(0, 0, 800, 600);
    GuiButton btn = new GuiButton("Click Me");
    btn.setPosition(20, 20);
    btn.setSize(120, 32);
    btn.onClick((void () {
        printline("Button clicked!");
    }));
    home.add(btn);
    win.showView(home);
    win.show();
    app.run();
}
```

**Non-goals (explicitly out of scope for v1):**

- A game engine, scene graph, or shader compiler.
- macOS / MoltenVK support (Windows + Linux only in v1).
- OS-native common controls (the whole point is they are NOT used).
- System-tray icons, global hotkeys, clipboard *monitoring* (one-shot copy
  via `ClipboardCopyControl` only), IME/complex text shaping.
- A vendored font engine: system TTF discovery/parsing/raster comes from
  `vulkan.qs` (`font.sr` / `text.sr` / `texture.sr`); this library only
  positions and draws text runs.
- SVG full-spec rendering: `SVGView` covers the flat path/shape subset v1
  needs (see S6); full filters/animation are later.
- Debug-utils messengers (blocked upstream; see `vulkan-silver` S7).

## 2. Hard constraints (from `FORBIDDEN.md` -- no exceptions)

- MUST be Silver (`.sr`) + the compilers' own emitted x86-64 only.
- MUST NOT add `.c/.h/.cpp/.hpp` (or any C/C++ suffix) anywhere in the repo.
- MUST NOT spawn `cmd` / `powershell` / `bash` / any shell, and MUST NOT ship
  `.ps1/.bat/.sh` helpers. Window creation and event pumping are **direct
  dynamic-library calls**, not subprocesses.
- MUST NOT shell out to `gcc`/`ld`/linkers. The compilers emit the PE
  (Windows) / ELF (Linux) themselves, including import tables.
- Every native entry point MUST be reached through a declared
  `nativeModules` grant and called by its exact export spelling. No manual
  `extern` blocks, no invented export names.
- The GUI library MUST NOT declare its own `vk*` grants. All Vulkan goes
  through `vulkan.qs` classes/functions. New native grants are allowed ONLY
  for window-system handles the wrapper does not cover (e.g. X11/Win32
  window creation), each behind a manifest-declared custom module.
- Reference headers under `/tmp` are read-only probe material: `grep` them
  for values/layouts, transcribe by hand into Silver code and Markdown
  tables. NEVER write any `.h/.c` content into the repo.

## 3. Deliverable: a `.qs` library that imports `vulkan.qs`

- The product is **one bundle**: `build/gui.qs` (QuickSilver v2 container,
  magic `QSLIB2` -- see DOCS/226). It carries minified Silver source +
  metadata (version, description, author, Silver version, copyright).
- Producing project manifest (`gui.srp`):

```srp
{
    name: "gui",
    version: "0.1.0",
    description: "Modern rounded Vulkan-drawn GUI controls",
    author: "Silver",
    copyright: "Copyright 2026 Silver",
    type: "quicksilver",
    entry: "src/gui.sr",
    sources: [ "src/gui.sr", "src/color.sr", ... ],
    output: "build/gui.qs",
    imports: ["../vulkan-silver/build/vulkan.qs"],
    nativeModules: [
        { module: "vulkan1", windows: "vulkan-1.dll", linux: "libvulkan.so.1" }
    ]
}
```

(`sources` lists every module file; see S8 for the map. The bundle merges
every listed source flat -- section order inside `sources` is the bundle
order. The `imports` entry is the `vulkan.qs` dependency: this library is
NOT standalone.)

- Consumers do **four** steps (all required):

```srp
{
    imports: ["../../vulkan-silver/build/vulkan.qs", "../../build/gui.qs"],
    nativeModules: [
        { module: "vulkan1", windows: "vulkan-1.dll", linux: "libvulkan.so.1" }
    ]
}
```

```silver
import * from vulkan;
import * from gui;
```

The consumer's own `nativeModules` entry is mandatory (DOCS/261 v1 rule):
a consumed `.qs` needing a custom module fails compilation naming the
missing declaration otherwise. Windowing modules (X11 on Linux, Win32
window on Windows) are declared the same way when the app creates real
windows; headless layout tests declare none.

- Module name is `gui` (`mod export gui;` in every `src/*.sr` file), so
  existing `import * from gui;` code (DOCS/189, DOCS/248) keeps working.
  This library REPLACES the std `gui` module when imported; it MUST NOT
  also declare `mod export vulkan;` or any other module name.

## 4. Supported OSs

| OS      | Window backend        | Rendering loader     | Status |
|---------|-----------------------|----------------------|--------|
| Windows | Win32 window (user32) | `vulkan-1.dll`       | v1 target |
| Linux   | X11 window (`libX11`) | `libvulkan.so.1`     | v1 target |

Rules:

- One universal widget body. The `vulkan1` bare name resolves per `--os`
  target to the mapped file, so NO `#on WINDOWS` / `#on LINUX` regions
  appear around imports or calls in library sources. There are never
  `*_win.sr` files.
- Where OS behavior differs by DATA (window-chrome button order, surface
  extension names, font roots), expose explicit per-OS constants and let
  the caller pick. Do NOT branch on `os.name()`: it is not target-aware on
  the Linux backend (returns an unpatched address int; see
  `vulkan-silver` S10.4).
- Headless / no-GPU MUST degrade gracefully: `GuiApp.run()` with no usable
  device shows the failure via `resultMessage()` text and exits non-zero --
  never a crash, never a shell-out. Layout-only tests (no window) MUST run
  with no native stanza at all.

## 5. Architecture (layers -- built bottom-up)

```text
Silver app
  └─ gui.qs public API (S6: Color/Font/Theme/Control/View/Window + 30 controls)
       └─ vulkan.qs public API (Instance/Device/Swapchain/text/texture/draw)
            └─ bare grants from vulkan1 (ONE import line, both OSes)
                 ├─ WINDOWS target → vulkan-1.dll PE imports
                 └─ LINUX target   → libvulkan.so.1 ELF dynamic entries (lazy)
```

| Layer | Responsibility | Notes |
|-------|----------------|-------|
| `Color` / `Font` / `Theme` | Look data: RGBA colors, typeface runs, Dark/Light/Custom palettes | Pure Silver, no natives |
| `Control` | Base class: x/y/width/height, visible, enabled, parent/children, event slots | All widgets `: Control` (see S6) |
| `View` | Screen in a window: fixed rect or full-window, swappable at runtime | Owns a control tree, not a surface |
| `GuiWindow` / `TitleBar` | Native window handle + custom chrome + active view | Only layer touching windowing natives |
| Widgets (S6 list) | One class per control, custom-drawn every frame | Draw via `vulkan.qs` only |
| `GuiApp` | Event loop, theme detection, frame pump | Detects system theme once at start |

Rendering rule: every pixel of every control is a `vulkan.qs` draw
(textured quad, rounded-rect fill, text run). No OS-native button, edit,
list, or dialog is ever instantiated.

Corner rule: `GUI_CORNER_RADIUS` (4) is the compiled-in default, not a
hardcoded shape. Radius resolves per control as **own override, else the
live look default** — `Control.setCornerRadius()` pins one control,
`setDefaultCornerRadius()` re-skins every control that has not pinned its
own. Widgets that want a square body (`HorizontalLine`, `Canvas`, `Label`,
`SVGView`) call `setCornerRadius(0)` in their constructor rather than
overriding `cornerRadius()`, so a caller can still round them afterwards.
No widget file may reintroduce a `cornerRadius()` override: doing so takes
the control back out of the caller's reach.

Edge rule: smoothing is the render target's job, not the geometry's. The
frame pump renders through a multisampled colour attachment that resolves
into the swapchain image (`vulkan-silver` S6 MSAA surface), so widget
corners, outlines and glyph quads all land anti-aliased without any widget
knowing about it. Sample count is queried per device
(`bestColorSamples(8)`), never assumed.

Border rule: a control's outline is **a lighter shade of that control's own
background**, never a fixed colour. `GuiTheme.border()` (58,58,68) is the
dark surface (30,30,36) lightened ~13% toward white, and any other fill
family derives its rim the same way — the accent fill (0,120,215) borders at
(33,138,220). A single high-contrast border (white, say) is the harshest
thing that can sit on a rounded corner: it traces the arc at partial
coverage and fights the fill's own resolved edge. Outlines are therefore
batched per colour family exactly as fills are, one line pipeline per family.

Outlines are inset half a pixel by `drawRoundRectStroke`, so a 1px border
lands on pixel centres and resolves at full strength. Stroking the fill's
integer boundary instead half-covers the columns either side and produces a
washed, ragged rim (measured (217,230,251) for what should have been solid
white) — the defect that made corners read as harsh.

## 6. Public API (v1 -- names are normative)

Conventions used below: `construct(...)` is the constructor; every
interactive control exposes `void ()` event registration (S7); getters are
plain methods; `destroy()`/`close()` (where present) are null-safe and
idempotent. No union types, no explicit-value enums, no generics anywhere.

```silver
// Look data (color.sr / font.sr / theme.sr)
class GuiColor {
    construct(int r, int g, int b, int a);
    int r(); int g(); int b(); int a();
    string toHex();
}
GuiColor rgb(int r, int g, int b);
GuiColor rgba(int r, int g, int b, int a);
class GuiFont {
    construct(string family, int size);
    string family(); int size(); bool bold(); bool italic();
    void setBold(bool v); void setItalic(bool v);
}
class GuiTheme {
    construct(string name);
    GuiColor background(); GuiColor foreground(); GuiColor accent();
    GuiColor surface(); GuiColor border(); GuiColor textDim();
    string name(); bool isDark();
}
GuiTheme themeDark();
GuiTheme themeLight();
GuiTheme detectSystemTheme();   // default at app start; caller may override
void setTheme(GuiTheme t);
GuiTheme currentTheme();
void setDefaultCornerRadius(int r);  // re-skins every non-overridden control
int defaultCornerRadius();           // GUI_CORNER_RADIUS until overridden

// Base + screen + window (control.sr / view.sr / window.sr / titlebar.sr)
class Control {
    construct(int x, int y, int w, int h);
    int x(); int y(); int width(); int height();
    void setPosition(int x, int y); void setSize(int w, int h);
    bool visible(); void setVisible(bool v);
    bool enabled(); void setEnabled(bool v);
    int cornerRadius();                  // own override, else the look default
    void setCornerRadius(int r);         // pin this control (negative -> 0)
    void useDefaultCornerRadius();       // drop the override
    bool hasCornerRadius();              // true while an override is set
    void add(Control child); void remove(Control child);
    int childCount(); Control childAt(int i);
}
class GuiView : Control {
    construct(int x, int y, int w, int h);
    void show(); void hide();
}
class GuiWindow {
    construct(string name, string title, int w, int h);
    string name(); string title(); void setTitle(string t);
    int width(); int height(); int handle();
    bool defaultTitleBar(); void setDefaultTitleBar(bool v);
    void showView(GuiView v); GuiView activeView();
    void show(); void close(); void destroy();
    void onClose(void () handler);
}
class TitleBar : Control {
    construct(string title);
    string title(); void setTitle(string t);
    int titleAlign(); void setTitleAlign(int a);  // 0 left, 1 center, 2 right
    string iconPath(); void setIcon(string p);
    void onMinimize(void () h); void onMaximize(void () h); void onClosePress(void () h);
}
int TITLE_ALIGN_LEFT(); int TITLE_ALIGN_CENTER(); int TITLE_ALIGN_RIGHT();

// App loop (app.sr)
class GuiApp {
    construct();
    void run(); void quit();
    void onFrame(void () handler);
}

// Widgets -- one class each, all `: Control` (files in S8)
class Box : Control { construct(int x, int y, int w, int h); }
class GuiButton : Control {
    construct(string text);
    string text(); void setText(string t);
    void onClick(void () handler);
}
class Canvas : Control {
    construct(int x, int y, int w, int h);
    void onDraw(void () handler);   // handler re-issues vulkan.qs draws
}
class CheckBox : Control {
    construct(string text);
    bool checked(); void setChecked(bool v);
    void onChange(void () handler); // read checked() inside the handler
}
class CheckListView : Control {
    construct(int x, int y, int w, int h);
    void addItem(string s); bool itemChecked(int i); void setItemChecked(int i, bool v);
    int itemCount(); string itemAt(int i);
    void onChange(void () handler);
}
class ClipboardCopyControl : Control {
    construct(string text);
    string text(); void setText(string t);
    void copy();                    // one-shot copy, no monitoring
    void onCopy(void () handler);
}
class ColorPicker : Control {
    construct(int x, int y, int w, int h);
    GuiColor picked(); void setPicked(GuiColor c);
    void onPick(void () handler);
}
class DateTimePicker : Control {
    construct(int x, int y, int w, int h);
    string value(); void setValue(string v);
    void onChange(void () handler);
}
class DropDownMenu : Control {      // menu BAR (File, Edit, ...): horizontal
    construct(int x, int y, int w, int h);  // top-level menus opening downward; NEVER a native menu
    void addMenu(string name); void addMenuItem(string menu, string item);
    string selected(); void onSelect(void () handler);
}
// DropDownSelector: read-only textbox-like field (NOT editable, NOT a menu
// bar). Shows selected() text; press opens the option list, pick one.
// NOTE: this class is ALWAYS named DropDownSelector. The well-known
// C-synonym for this control MUST NOT appear in code, comments, or docs.
class DropDownSelector : Control {
    construct(int x, int y, int w, int h);
    void addOption(string s); int selectedIndex(); string selected();
    void setSelected(int i); int optionCount(); string optionAt(int i);
    void onSelect(void () handler);
}
class HorizontalLine : Control { construct(int x, int y, int w); }
class GuiImageView : Control {
    construct(string path);
    string path(); void setPath(string p);
}
class Label : Control {
    construct(string text);
    string text(); void setText(string t);
    string link(); void setLink(string url);  // empty = plain label
    void onLinkOpen(void () handler);
}
class ListView : Control {
    construct(int x, int y, int w, int h);
    void addItem(string s); int selectedIndex(); string selected();
    int itemCount(); string itemAt(int i);
    void onSelect(void () handler);
}
class Popup : Control {             // modal + centered toast in one class
    construct(string text);
    void showModal(); void showToast(int ms); void dismiss();
    bool modal(); void setModal(bool v);
    void onDismiss(void () handler);
}
class ProgressBar : Control {
    construct(int x, int y, int w, int h);
    int value(); void setValue(int v); int maximum(); void setMaximum(int m);
}
class RadioButton : Control {
    construct(string text, string group);
    bool selected(); void setSelected(bool v); string group();
    void onSelect(void () handler);
}
class Slider : Control {            // 1-value or 2-value via second handle
    construct(int min, int max, int value);
    int min(); int max(); int value(); void setValue(int v);
    int value2(); void setValue2(int v); bool dual(); void setDual(bool v);
    void onChange(void () handler);
}
class SVGView : Control {           // flat path/shape subset only (see S10)
    construct(string path);
    string path(); void setPath(string p);
}
class TabControl : Control {
    construct(int x, int y, int w, int h);
    void addTab(string name); int activeTab(); void setActiveTab(int i);
    int tabCount(); string tabAt(int i);
    void onTabChange(void () handler);
}
class Table : Control {
    construct(int x, int y, int w, int h);
    void setColumns(string[] names); void addRow(string[] cells);
    int rowCount(); int colCount(); string cellAt(int r, int c);
    void onSelect(void () handler);
}
class TabView : Control {           // page host driven by a TabControl
    construct(int x, int y, int w, int h);
    void setTabs(TabControl t); void showPage(int i); int activePage();
}
class TextArea : Control {
    construct(int x, int y, int w, int h);
    string text(); void setText(string t);
    void onChange(void () handler);
}
class TextBox : Control {           // kind: "text"|"password"|"email"|"numeric"
    construct(string kind);
    string kind(); string text(); void setText(string t);
    void onChange(void () handler); void onSubmit(void () handler);
}
class TreeView : Control {
    construct(int x, int y, int w, int h);
    void addNode(string path); string selected(); int nodeCount();
    void onSelect(void () handler);
}
class ToggleSwitch : Control {
    construct(int x, int y, int w, int h);
    bool on(); void setOn(bool v);
    void onToggle(void () handler);
}
class Tooltip : Control {
    construct(string text);
    void attach(Control target); string text(); void setText(string t);
    void showTip(); void hideTip();
}
```

Follow-up milestones extend this shape mechanically (one file, one class,
`void ()` events only): data-grid editing, rich-text runs, drag/drop,
scroll containers, virtualized lists.

## 7. Look, theme, and event rules

- SAME PIXELS EVERYWHERE: default metrics (corner radius, padding, border
  width, focus ring, font sizes) are constants in `theme.sr`. No control
  reads an OS theme API at draw time; `detectSystemTheme()` runs ONCE at
  app start and picks `themeDark()` / `themeLight()` -- everything after
  that is data-driven.
- ROUNDED BY DEFAULT: buttons, text fields, popups, tooltips, toggles, and
  title bar use rounded fills. `HorizontalLine` and table grid lines are
  the only sharp 1-px elements.
- THEME CLASS: `GuiTheme` carries background/foreground (accent, surface,
  border, dim text). Custom themes are `new GuiTheme("name")` + setter
  calls (or a helper constructor); `setTheme()` swaps live. Controls MUST
  NOT hardcode RGB literals at draw sites -- always read the current theme.
- TITLE BAR: custom-drawn, identical on Windows/Linux. Icon left, title
  `TITLE_ALIGN_*` (default center), min/max/close at the trailing edge.
  `setDefaultTitleBar(false)` hides the OS chrome and shows this bar;
  `true` keeps the OS frame (for accessibility/debug). macOS button order
  is out of scope (v1 OSs are Windows + Linux).
- VIEWS: a `GuiView` is a full control tree with either an explicit rect
  or the whole window. `showView()` swaps the active tree; state belongs
  to the view (switching back restores it). Views never own surfaces.
- EVENTS: every handler is `void ()` (DOCS/259). A control STORES the
  handler address and invokes it with zero arguments. Handlers read state
  (`checked()`, `selected()`, `text()`, `value()`) instead of receiving
  payloads. Controls MUST have at least hover/press semantics where
  applicable (Button: click; TextBox: change+submit; Slider: change).
- TEXT INPUT KINDS: `TextBox` `kind` is a whole-string `==` check
  (`"password"` masks via atlas glyphs, `"numeric"` filters digits,
  `"email"` validates on submit). Never per-char flag chains.

## 8. Layout, style, and testing

- Layout inside this folder (project roots stay clean; binaries -> `build/`):

```text
vulkan-gui-silver/
  SPEC.md                  // this file (normative)
  gui.srp                  // type: quicksilver manifest (+ imports vulkan.qs)
  src/                     // one file per area, EVERY file declares `mod export gui`
    gui.sr                 // facade: module decl + look constants index + notes (no logic)
    color.sr               // GuiColor + rgb()/rgba() helpers
    font.sr                // GuiFont
    theme.sr               // GuiTheme + themeDark()/themeLight()/detectSystemTheme()
    control.sr             // Control base (: inheritance root)
    app.sr                 // GuiApp event loop + frame pump
    view.sr                // GuiView
    window.sr              // GuiWindow (multi-window, defaultTitleBar, showView)
    titlebar.sr            // TitleBar + TITLE_ALIGN_* constants
    box.sr                 // Box + HorizontalLine
    button.sr              // GuiButton
    label.sr               // Label (plain + link)
    textinput.sr           // TextBox + TextArea
    toggle.sr              // CheckBox + RadioButton + ToggleSwitch
    list.sr                // ListView + CheckListView + TreeView + Table
    tab.sr                 // TabControl + TabView
    dropdown_menu.sr       // DropDownMenu (menu bar: File, Edit, ...)
    dropdown_selector.sr   // DropDownSelector (read-only press-to-pick field)
    picker.sr              // ColorPicker + DateTimePicker
    slider.sr              // Slider (single/dual) + ProgressBar
    popup.sr               // Popup (modal/toast) + Tooltip
    canvas.sr              // Canvas (custom vulkan.qs draws)
    image.sr               // GuiImageView + SVGView (flat subset)
    clipboard.sr           // ClipboardCopyControl (one-shot copy)
  examples/basic_demo/     // consumer: demo.srp (imports + nativeModules) + demo.sr
  build/                   // gui.qs + demo binaries (never loose elsewhere)
```

- Module rules (same split model as `vulkan-silver` S8, verified there):
  - PUBLIC SURFACE: every `src/*.sr` declares `mod export gui`, so
    consumers keep writing exactly `import * from gui;`. No sibling imports:
    bundle compilation merges all module items flat, so a free function,
    class, or global in any module is visible in every other module and
    consumer. The facade `gui.sr` carries no logic.
  - FLAT DISPATCH: cross-module calls resolve by BARE NAME + arity --
    every top-level free-function name MUST stay globally unique across all
    modules. Method names are exempt (receiver-typed dispatch: every class
    keeps its own `setText()`/`onChange()`). Audit before each release.
  - REGIONS: `#on`/`#off` markers are FORBIDDEN in all `src/*.sr` files
    (bundles lex raw; one marker breaks every consumer build).
    OS-specific roots stay in preprocessed consumer sources.
- Silver style (`REQUIRED_CODE_STYLE.md`): `for (int i = 0; i < n; i++)`,
  `i++`, whole-string `==` checks (kinds, alignments, theme names).
- Memory safety: over-allocate control/row buffers by one entry;
  `destroy()`/`close()`/`dismiss()` null-safe and idempotent; out-params
  are fresh zeroed buffers; uninitialized control locals are null and
  null-receiver `valid()`-style guards are safe, so one unconditional
  teardown block covers partial setup.
- Verification (per milestone, same harness style as `vulkan-silver` S8):
  `gui.qs` builds; a headless layout test (no window, no natives) checks
  geometry/theme/trees and exits 0; consumer sources compile for BOTH
  `--os WINDOWS` and `--os LINUX`; the Linux demo opens a real window,
  draws every control at least once, fires each event at least once, swaps
  two views, toggles Dark/Light/Custom, and exits 0. Stanza-less layout
  binary links without `libvulkan` (lazy).

## 9. Roadmap (definition of done)

- [x] M1: `gui.srp` builds `build/gui.qs`; `Color/Font/Theme/Control/View/
  Window/TitleBar/App` + `Button/Label/TextBox/Canvas/Box` run in
  `examples/basic_demo` on Linux (two X11 windows 1100x750 + 640x480, two
  swapchains 4+4 images, views swap 1/3->2/3->3/3 in titles, theme toggle,
  click/change/submit events, 600/600 presented, exit 0); both-target
  compile clean.
- [x] M1c (compositing): per-frame stroke compositing of the ACTIVE view's
  widget pixels over the clear pass -- demo-side sharp rect outlines +
  `drawText` runs mirrored from the widgetTrace layout (uppercase glyph
  set), buf-vertex + white-fragment `createLinePipeline`s (one per
  swapchain extent, shared layout), one shared 65536-byte host-coherent
  vertex buffer, exact-per-frame staging (`int[8192]`, 8 bytes/vert),
  consumer-side `linux.libc` `memcpy` upload (zero new `vk*` grants --
  still 80 total), transient per-frame re-record; view switching changes
  PIXELS (1/3 ALL dense 30-control field vs 2/3 SETTINGS vs 3/3 ABOUT);
  both windows stay visibly fresh (alternating presents, consecutive
  `FRAME n` counters); screenshot census shows cornflower clear +
  thousands of white stroke-text pixels (never monochrome); graceful
  degrade + reverse-order teardown kept; both-target compile clean.
- [ ] M2: selection controls (`CheckBox/RadioButton/ToggleSwitch/Slider/
  ProgressBar/ListView/DropDownSelector/TabControl/TabView`) + headless
  layout test green.
- [ ] M3: data controls (`Table/TreeView/CheckListView/TextArea/
  DropDownMenu/ColorPicker/DateTimePicker/Popup/Tooltip/GuiImageView/
  ClipboardCopyControl/HorizontalLine`) + Win32 window milestone on
  Windows hardware.
- [ ] M4: `SVGView` flat-subset + custom `TitleBar` (alignments, icon,
  min/max/close) on both OSs; full 30-control demo with Dark/Light/Custom
  screenshots pixel-compared.
- [ ] M5: virtualized lists, scroll containers, drag/drop, rich-text runs.

## 10. Open questions and language findings (decided -- do not re-probe)

1. Event payloads: settled -- `void ()`-only (DOCS/259, `vulkan-silver`
   S10). Handlers read control state; no `(bool state)` / `(int x, int y)`
   signatures exist in v1. Revisit if the language gains
   indirect-with-args.
2. Look source: settled -- all metrics come from `GuiTheme` data.
   `detectSystemTheme()` is start-up-only; per-frame OS queries are
   forbidden (same class as the `os.name()` finding in `vulkan-silver`
   S10.4).
3. `SVGView` scope: flat paths/shapes/text only in v1 (no filters,
   animation, scripting, external refs). Anything richer is a v2 story.
4. C-synonym ban: the well-known C-synonym for DropDownSelector is BANNED
   in code, comments, and docs. The class is `DropDownSelector`, always.
   (This section states the ban without spelling the banned word.)
5. Window-handle handoff: like `vulkan-silver` M2, consumer manifests
   declare the windowing module (`x11` -> `libX11.so.6` on Linux,
   Win32 `user32` names on Windows); the library never hardcodes them.

## 11. References

- `../SPEC.md`, `../FORBIDDEN.md`, `../PARITY.md`, `../REQUIRED_CODE_STYLE.md`
- `../DOCS/` -- esp. 189 (gui), 248 (window gui), 229/230 (keyboard/mouse),
  226 (qs lib files), 227 (spinners), 259 (void()-only functions),
  260 (preprocessor), 261 (native modules -- the only bridge)
- `../memory safety/` -- `MEMORY_SAFETY.md`, `MEMORY_GUARD.md`
- `../vulkan-silver/SPEC.md` -- the rendering substrate + S10 findings
- `../vulkan-silver/references/EXPORTS.md` -- the static surface (read-only)

(End of file)
