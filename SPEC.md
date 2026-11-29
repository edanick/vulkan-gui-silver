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
    App app = new App();
    Window win = new Window("main", "Silver App", 800, 600);
    View home = new View(0, 0, 800, 600);
    Button btn = new Button("Click Me");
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
    imports: ["../vulkan-silver/build/vulkan.qs", "../ecss/build/ecss.qs"],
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
    imports: ["../../vulkan-silver/build/vulkan.qs", "../../ecss/build/ecss.qs", "../../build/gui.qs"],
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
- Headless / no-GPU MUST degrade gracefully: `App.run()` with no usable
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
| `Window` / `TitleBar` | Native window handle + custom chrome + active view | Only layer touching windowing natives |
| Widgets (S6 list) | One class per control, custom-drawn every frame | Draw via `vulkan.qs` only |
| `App` | Event loop, theme detection, frame pump | Detects system theme once at start |

Rendering rule: every pixel of every control is a `vulkan.qs` draw
(textured quad, rounded-rect fill, text run). No OS-native button, edit,
list, or dialog is ever instantiated.

Corner rule: `CORNER_RADIUS` (4) is the compiled-in default, not a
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
background**, never a fixed colour. `Theme.border()` (58,58,68) is the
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
class Color {
    construct(int r, int g, int b, int a);
    int r(); int g(); int b(); int a();
    string toHex();
}
Color rgb(int r, int g, int b);
Color rgba(int r, int g, int b, int a);
class Font {
    construct(string family, int size);
    string family(); int size(); bool bold(); bool italic();
    void setBold(bool v); void setItalic(bool v);
}
class Theme {
    construct(string name);
    Color background(); Color foreground(); Color accent();
    Color surface(); Color border(); Color textDim();
    string name(); bool isDark();
}
Theme themeDark();
Theme themeLight();
Theme detectSystemTheme();   // default at app start; caller may override
void setTheme(Theme t);
Theme currentTheme();
void setDefaultCornerRadius(int r);  // re-skins every non-overridden control
int defaultCornerRadius();           // CORNER_RADIUS until overridden

// Base + screen + window (control.sr / view.sr / window.sr / titlebar.sr)
class Control {
    construct(int x, int y, int width, int height);
    int x(); int y(); int width(); int height();
    void setPosition(int x, int y); void setSize(int width, int height);
    bool visible(); void setVisible(bool v);
    bool enabled(); void setEnabled(bool v);
    int cornerRadius();                  // own override, else the look default
    void setCornerRadius(int radius);         // pin this control (negative -> 0)
    void useDefaultCornerRadius();       // drop the override
    bool hasCornerRadius();              // true while an override is set
    void add(Control child); void remove(Control child);
    void detach(Control child);   // shared filter behind remove(), no dirty mark
    int childCount(); Control childAt(int index);
}
class View : Control {
    construct(int x, int y, int width, int height);
    void show(); void hide();
    void append(Control child); void remove(Control child);
}
class Window {
    construct(string windowName, string windowTitle, int width, int height);
    string name(); string title(); void setTitle(string title);
    int width(); int height(); int handle();
    bool defaultTitleBar(); void setDefaultTitleBar(bool v);
    void showView(View v); View activeView();
    void show(); void close(); void destroy();
    void onClose(void () handler);
}
class TitleBar : Control {
    construct(string title);
    string title(); void setTitle(string title);
    int titleAlign(); void setTitleAlign(int a);  // 0 left, 1 center, 2 right
    string iconPath(); void setIcon(string p);
    void onMinimize(void () h); void onMaximize(void () h); void onClosePress(void () h);
}
int TITLE_ALIGN_LEFT(); int TITLE_ALIGN_CENTER(); int TITLE_ALIGN_RIGHT();

// App loop (app.sr)
class App {
    construct();
    void run(); void quit();
    void onFrame(void () handler);
}

// Widgets -- one class each, all `: Control` (files in S8)
class Box : Control { construct(int x, int y, int width, int height); }
class Button : Control {
    construct(string text);
    string text(); void setText(string newText);
    void onClick(void () handler);
}
class Canvas : Control {
    construct(int x, int y, int width, int height);
    void onDraw(void () handler);   // handler re-issues vulkan.qs draws
}
class CheckBox : Control {
    construct(string text);
    bool checked(); void setChecked(bool isChecked);
    void onChange(void () handler); // read checked() inside the handler
}
class CheckListView : Control {
    construct(int x, int y, int width, int height);
    void addItem(string itemText); bool itemChecked(int index); void setItemChecked(int index, bool isChecked);
    int itemCount(); string itemAt(int i);
    void onChange(void () handler);
}
class ClipboardCopyControl : Control {
    construct(string text);
    string text(); void setText(string newText);
    void copy();                    // one-shot copy, no monitoring
    void onCopy(void () handler);
}
class ColorPicker : Control {
    construct(int x, int y, int width, int height);
    Color picked(); void setPicked(Color newColor);
    void onPick(void () handler);
}
class DateTimePicker : Control {
    construct(int x, int y, int width, int height);
    string value(); void setValue(string newValue);
    void onChange(void () handler);
}
class DropDownMenu : Control {      // menu BAR (File, Edit, ...): horizontal
    construct(int x, int y, int width, int height);  // top-level menus opening downward; NEVER a native menu
    void addMenu(string name); void addMenuItem(string menu, string item);
    string selected(); void onSelect(void () handler);
    int trigger(); void setTrigger(int t);  // MENU_TRIGGER_HOVER (default) or MENU_TRIGGER_CLICK
}
int MENU_TRIGGER_HOVER(); int MENU_TRIGGER_CLICK();
// DropDownSelector: read-only textbox-like field (NOT editable, NOT a menu
// bar). Shows selected() text; press opens the option list, pick one.
// NOTE: this class is ALWAYS named DropDownSelector. The well-known
// C-synonym for this control MUST NOT appear in code, comments, or docs.
class DropDownSelector : Control {
    construct(int x, int y, int width, int height);
    void addOption(string s); int selectedIndex(); string selected();
    void setSelected(int index); int optionCount(); string optionAt(int i);
    void onSelect(void () handler);
}
class HorizontalLine : Control { construct(int x, int y, int width); }
class Image : Control {
    construct(string path);
    string path(); void setPath(string p);
}
class Label : Control {
    construct(string text);
    string text(); void setText(string newText);
    string link(); void setLink(string url);  // empty = plain label
    void onLinkOpen(void () handler);
}
class ListView : Control {
    construct(int x, int y, int width, int height);
    void addItem(string itemText); int selectedIndex(); string selected();
    int itemCount(); string itemAt(int i);
    void onSelect(void () handler);
}
class Popup : Control {             // modal + centered toast in one class
    construct(string text);
    void showModal(); void showToast(int milliseconds); void dismiss();
    bool modal(); void setModal(bool v);
    void onDismiss(void () handler);
}
class ProgressBar : Control {
    construct(int x, int y, int width, int height);
    int value(); void setValue(int newValue); int maximum(); void setMaximum(int m);
}
class RadioButton : Control {
    construct(string text, string group);
    bool selected(); void setSelected(bool v); string group();
    void onSelect(void () handler);
}
class Slider : Control {            // 1-value or 2-value via second handle
    construct(int minimum, int maximum, int initialValue);
    int min(); int max(); int value(); void setValue(int newValue);
    int secondValue(); void setSecondValue(int newValue); bool dual(); void setDual(bool v);
    void onChange(void () handler);
}
class SVGView : Control {           // flat path/shape subset only (see S10)
    construct(string path);
    string path(); void setPath(string p);
}
class TabControl : Control {
    construct(int x, int y, int width, int height);
    void addTab(string name); int activeTab(); void setActiveTab(int index);
    int tabCount(); string tabAt(int i);
    void onTabChange(void () handler);
}
class Table : Control {
    construct(int x, int y, int width, int height);
    void setColumns(string[] columnNames); void addRow(string[] cellValues);
    int rowCount(); int colCount(); string cellAt(int row, int column);
    void onSelect(void () handler);
}
class TabView : Control {           // page host driven by a TabControl
    construct(int x, int y, int width, int height);
    void setTabs(TabControl t); void showPage(int index); int activePage();
}
class TextArea : Control {
    construct(int x, int y, int width, int height);
    string text(); void setText(string newText);
    void onChange(void () handler);
}
class TextBox : Control {           // kind: "text"|"password"|"email"|"numeric"
    construct(string kind);
    string kind(); string text(); void setText(string newText);
    void onChange(void () handler); void onSubmit(void () handler);
}
class TreeView : Control {
    construct(int x, int y, int width, int height);
    void addNode(string nodePath); string selected(); int nodeCount();
    void onSelect(void () handler);
}
class ToggleSwitch : Control {
    construct(int x, int y, int width, int height);
    bool on(); void setOn(bool v);
    void onToggle(void () handler);
}
class Tooltip : Control {
    construct(string text);
    void attach(Control target); string text(); void setText(string newText);
    void showTip(); void hideTip();
}
```

Follow-up milestones extend this shape mechanically (one file, one class,
`void ()` events only): data-grid editing, rich-text runs, drag/drop,
scroll containers, virtualized lists.

### DOM mutation examples (`append` / `remove` / `children`)

`append()` is the scroll-aware have-path on a `View`: it adds the child,
re-maps the view's owned scroll bar over the new overflow window, and marks
the tree dirty in one step. `remove()` overrides `Control.remove()` and
re-syncs the same way (both share `detach()`, so the filter lives in exactly
one place). The child list itself is private: callers read it through
`childCount()` / `childAt()`, which is null-safe past the ends.

```silver
// ✅ Positive: append() re-syncs the scroll bar + marks dirty.
home.append(btn);
home.append(card);

// ✅ Positive: remove() removes and re-syncs the same way.
home.remove(oldCard);

// ✅ Positive: read children through childCount()/childAt(), null-checked.
for (int i = 0; i < home.childCount(); i++) {
    Control child = home.childAt(i);
    if (child != null) {
        child.setVisible(true);
    }
}

// ❌ Negative: raw add() on a View skips the scroll re-sync.
home.add(btn);

// ❌ Negative: no direct list access -- children is private, use childAt().
home.children.push(btn);

// ❌ Negative: childAt() past the end returns null -- never skip the check.
Control missing = home.childAt(99);
missing.setVisible(true);

// ❌ Negative: the old names are gone -- adopt()/forget() do not exist.
home.adopt(btn);
home.forget(oldCard);
```

### Naming examples (generic consumer names)

Consumer-facing names carry NO library affix -- no `gui` / `libname` /
`vulkangui` / `silvervulkangui` prefix, suffix, or otherwise. The module
itself stays `gui` (`import * from gui;` -- library identity), and
internal helpers are also plain generic bare words (`colorHexByte`,
`windowTakeHandle`, `gallery*`, `pump*`, `kind*`, `textClip*` -- every
top-level free-function name MUST stay globally unique by the
flat-dispatch rule, so audit before each release). Every class, function,
and look constant anyone writes is a plain generic word with no prefix.

```silver
// ✅ Positive: generic class names.
App app = new App();
Window win = new Window("main", "Silver App", 800, 600);
View home = new View(0, 0, 800, 600);
Button btn = new Button("Click Me");
Color ink = rgb(243, 243, 246);
Font face = new Font("System", FONT_SIZE);
Theme dark = themeDark();
GuiHost host = new GuiHost();

// ✅ Positive: unprefixed look constants.
int radius = CORNER_RADIUS;
int cardRadius = RADIUS_CARD;
int windowRadius = RADIUS_WINDOW;
int pad = PADDING;
int border = BORDER_WIDTH;
int focus = FOCUS_WIDTH;
int small = FONT_SMALL;
int title = FONT_TITLE;

// ❌ Negative: Gui-prefixed class names do not exist.
GuiApp app = new GuiApp();            // use App
GuiWindow win = new Window("x", "y", 1, 1); // use Window, never GuiWindow
GuiButton btn = new GuiButton("Go");  // use Button
GuiColor ink = new GuiColor(0, 0, 0, 255); // use Color
GuiView home = new GuiView(0, 0, 1, 1);    // use View
GuiFont face = new GuiFont("System", 14);  // use Font
GuiTheme dark = themeDark();          // use Theme

// ❌ Negative: GUI_-prefixed constants do not exist.
int radius = GUI_CORNER_RADIUS;       // use CORNER_RADIUS
int pad = GUI_PADDING;                // use PADDING
int size = GUI_FONT_SIZE;             // use FONT_SIZE
int focus = GUI_FOCUS_WIDTH;          // use FOCUS_WIDTH
```

One collision resolution is recorded here, not hidden: `vulkan.qs`
already exports `ImageView`, and consumers merge both bundles flat, so
this library's raster holder is `Image` (`class Image : Control`), not
`ImageView`. The pair coexists with no clash: `vulkan.ImageView` beside
`gui.Image`.

Coordinates are always `x` and `y` -- methods (`x()`/`y()`), params
(`(x, y, width, height)`), never `positionX`/`positionY` anywhere. `x`/`y`
are always exempt alongside the channel `r`/`g`/`b`/`a` names, never
negatives; `width`/`height` stay full words.

## 7. Look, theme, and event rules

- SAME PIXELS EVERYWHERE: default metrics (corner radius, padding, border
  width, focus ring, font sizes) are constants in `theme.sr`. No control
  reads an OS theme API at draw time; `detectSystemTheme()` runs ONCE at
  app start and picks `themeDark()` / `themeLight()` -- everything after
  that is data-driven.
- ROUNDED BY DEFAULT: buttons, text fields, popups, tooltips, toggles, and
  title bar use rounded fills. `HorizontalLine` and table grid lines are
  the only sharp 1-px elements.
- THEME CLASS: `Theme` carries background/foreground (accent, surface,
  border, dim text). Custom themes are `new Theme("name")` + setter
  calls (or a helper constructor); `setTheme()` swaps live. Controls MUST
  NOT hardcode RGB literals at draw sites -- always read the current theme.
- TITLE BAR: custom-drawn, identical on Windows/Linux. Icon left, title
  `TITLE_ALIGN_*` (default center), min/max/close at the trailing edge.
  `setDefaultTitleBar(false)` hides the OS chrome and shows this bar;
  `true` keeps the OS frame (for accessibility/debug). macOS button order
  is out of scope (v1 OSs are Windows + Linux).
  Alignment travels as plain `int` (no enums in the language): `0` left,
  `1` center, `2` right, spelled `TITLE_ALIGN_LEFT()` / `TITLE_ALIGN_CENTER()` /
  `TITLE_ALIGN_RIGHT()` and read back through `titleAlign()`.

  ```silver
  // ✅ Positive: align through the TITLE_ALIGN_* int constants.
  TitleBar bar = new TitleBar("Silver App");
  bar.setTitleAlign(TITLE_ALIGN_LEFT());
  bar.setTitleAlign(TITLE_ALIGN_CENTER());
  bar.setTitleAlign(TITLE_ALIGN_RIGHT());
  int current = bar.titleAlign();

  // ❌ Negative: no enums, no strings for alignment.
  bar.setTitleAlign("center");
  ```

  Menu open triggers travel as plain `int` exactly like title alignment
  (no enums in the language): `MENU_TRIGGER_HOVER()` opens the hovered
  top-level menu with no click (the default), `MENU_TRIGGER_CLICK()`
  opens on press only, read back through `trigger()`.

  ```silver
  // ✅ Positive: hover opens by default; opt into click explicitly.
  DropDownMenu menu = new DropDownMenu(0, 0, 1180, 44);
  int t = menu.trigger();               // MENU_TRIGGER_HOVER()
  menu.setTrigger(MENU_TRIGGER_CLICK()); // press-to-open from here on

  // ❌ Negative: no enums, no strings, no other ints for the trigger.
  menu.setTrigger("hover");
  menu.setTrigger(7);
  ```
- VIEWS: a `View` is a full control tree with either an explicit rect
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
    color.sr               // Color + rgb()/rgba() helpers
    font.sr                // Font
    theme.sr               // Theme + themeDark()/themeLight()/detectSystemTheme()
    control.sr             // Control base (: inheritance root)
    app.sr                 // App event loop + frame pump
    view.sr                // View
    window.sr              // Window (multi-window, defaultTitleBar, showView)
    titlebar.sr            // TitleBar + TITLE_ALIGN_* constants
    box.sr                 // Box + HorizontalLine
    button.sr              // Button
    label.sr               // Label (plain + link)
    textinput.sr           // TextBox + TextArea
    toggle.sr              // CheckBox + RadioButton + ToggleSwitch
    list.sr                // ListView + CheckListView + TreeView + Table
    tab.sr                 // TabControl + TabView
    dropdown_menu.sr       // DropDownMenu (menu bar: File, Edit, ...)
    dropdown_selector.sr   // DropDownSelector (read-only press-to-pick field)
    picker.sr              // ColorPicker + DateTimePicker
    slider.sr              // Slider (single/dual) + ProgressBar
    scrollbar.sr           // ScrollBar vertical/horizontal + auto-hide
    popup.sr               // Popup (modal/toast) + Tooltip
    canvas.sr              // Canvas (custom vulkan.qs draws)
    image.sr               // Image + SVGView (flat subset)
    clipboard.sr           // ClipboardCopyControl (one-shot copy)
    palette.sr             // look-data bridge: 15 roles over the live theme,
                           // border rule, shadow/radii, color packing
    stage.sr               // retained staging + *Col/atlas/shadow emitters
    host.sr                // GuiHost: single DOM frame owner + input pump
    styling.sr             // ecss bridge: applyStyleSheet / styleWindow, layout flow
    eml.sr                 // EML markup parser (EmlNode / EmlDocument)
    ui.sr                  // Ui: eml -> live window, bindings, typed finders
  tools/emlc/             // emlc: markup + Logic file -> generated binding module
  examples/eml_test/      // headless EML + ecss bridge checks
  examples/eml_demo/      // Silver Tasks: ui/*.eml + ui/*.ecss + src/{tasks,tasks_eml,host}.sr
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
  DropDownMenu/ColorPicker/DateTimePicker/Popup/Tooltip/Image/
  ClipboardCopyControl/HorizontalLine`) + Win32 window milestone on
  Windows hardware.
- [ ] M4: `SVGView` flat-subset + custom `TitleBar` (alignments, icon,
  min/max/close) on both OSs; full 30-control demo with Dark/Light/Custom
  screenshots pixel-compared.
- [ ] M5: virtualized lists, scroll containers, drag/drop, rich-text runs.
- [x] M6 (markup + styles, headless): EML markup (`EML.md`) and ecss
  stylesheets (`../ecss/SPEC.md`) build the same Control trees as code;
  `applyStyleSheet` styles code-built trees too. Control gained name /
  style class / own style / colour overrides (drawBg/Fg/Line route through
  styleBg/Fg/Line). emlc generates handler bindings + typed accessors from
  the `Logic` file. Verified: ecss_test 110/110, eml_test 174/174,
  eml_demo `--check` exit 0, gallery/basic_demo/stage compile for both
  targets. Pending: first windowed run of eml_demo; Theme colours from
  ecss; Tooltip attribute. (scrollbar_demo fails to compile before and
  after this milestone: `pumpHitView` / `DestroyWindow` in its own source.)

## 10. Open questions and language findings (decided -- do not re-probe)

1. Event payloads: settled -- `void ()`-only (DOCS/259, `vulkan-silver`
   S10). Handlers read control state; no `(bool state)` / `(int x, int y)`
   signatures exist in v1. Revisit if the language gains
   indirect-with-args.
2. Look source: settled -- all metrics come from `Theme` data.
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
6. Int/double boundary: settled -- an `int` argument passed to a `double`
   parameter arrives with its bits reinterpreted (int 6 reads as ~3e-323,
   not 6.0), while `double d = intExpr;` assignment and mixed `int + double`
   arithmetic convert correctly; conversely `int i = doubleExpr;`
   assignment does NOT convert (7.9 reads back as 4620580627691444634),
   so int snapshots of double math must be restructured, never assigned.
   Geometry helpers taking doubles (`galleryDiagBar`,
   `galleryTri`) therefore take true doubles from every caller: int
   coordinates ride `double t = intExpr;` temporaries, and their internal
   view-cull math stays in double space mirroring `galleryViewCulls`
   (which itself stays pure-int). Bare `0` / `1`
   offsets are forbidden for the same reason (use `0.0` / `1.0`).
   Violations collapse to pixel (0,0) or cull everything: that is how the
   checkbox ticks, dropdown chevrons, calendar glyphs, nav arrows and the
   SVG triangle rendered invisibly until this rule landed. Do not re-probe.

## 11. References

- `../SPEC.md`, `../FORBIDDEN.md`, `../PARITY.md`, `../REQUIRED_CODE_STYLE.md`
- `../DOCS/` -- esp. 189 (gui), 248 (window gui), 229/230 (keyboard/mouse),
  226 (qs lib files), 227 (spinners), 259 (void()-only functions),
  260 (preprocessor), 261 (native modules -- the only bridge)
- `../memory safety/` -- `MEMORY_SAFETY.md`, `MEMORY_GUARD.md`
- `../vulkan-silver/SPEC.md` -- the rendering substrate + S10 findings
- `../vulkan-silver/references/EXPORTS.md` -- the static surface (read-only)

(End of file)
