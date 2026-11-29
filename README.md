# vulkan-gui-silver (`gui.qs`)

A modern, rounded, custom-drawn GUI controls library for **Silver**, rendered
entirely through [`vulkan.qs`](../vulkan-silver) (Vulkan) draw calls and
shipped as a QuickSilver library bundle **`gui.qs`**.

Every pixel of every control is a `vulkan.qs` draw — a textured quad, a
rounded-rect fill, a text run. No OS-native button, edit box, list or dialog is
ever instantiated, so the look is identical on every OS by default.

The library also ships **EML** (`EML.md`): a markup language and stylesheet
bridge for describing windows declaratively, plus `emlc`, a generator that
turns `.eml` markup into Silver binding code.

## Highlights

- **~30 controls**, each custom-drawn every frame: `Button`, `Label`, `TextBox`,
  `TextArea`, `CheckBox`, `RadioButton`, `ToggleSwitch`, `Slider`,
  `ProgressBar`, `ListView`, `CheckListView`, `TreeView`, `Table`,
  `TabControl`, `TabView`, `DropDownMenu`, `DropDownSelector`, `ColorPicker`,
  `DateTimePicker`, `Popup`, `Tooltip`, `Canvas`, `Image`, `SVGView`,
  `ScrollBar`, `ClipboardCopyControl`, `Box`, `HorizontalLine`.
- **Theming from data, not the OS**: `themeDark()`, `themeLight()` and
  `detectSystemTheme()` (read once at start-up) supply every colour; no
  control reads an OS theme API at draw time.
- **Rounded by default**: radius is a live look default, per-control
  overridable, and re-skinnable across every control at once.
- **Views**: a `View` is a full control tree; `showView()` swaps trees and
  state comes back with them.
- **EML markup + ECSS stylesheets**: describe a window in `.eml`, style it in
  `.ecss`, write plain Silver handlers — or mix markup and code freely.
- **Extension hooks**: `src/extension.sr` lets a sibling library add its own
  `Control` subclasses (paint, pointer, layout, clip, events) without forking
  a widget.

## Repository layout

| Path | Purpose |
| --- | --- |
| `SPEC.md` | The normative contract: public API, look rules, layout, milestones, open questions. |
| `EML.md` | EML markup reference: syntax, elements, layout, the generator, the `Ui` API. |
| `gui.srp` | Bundle manifest for the library. |
| `src/` | 32 modules, one per area. Every file declares `mod export gui`. |
| `tools/emlc/` | `emlc`: the EML -> Silver binding generator. |
| `examples/basic_demo/` | Consumer: one window, three views, core widgets, theme toggle. |
| `examples/gallery/` | The full controls gallery, plus `GALLERY_SPEC.md` (the visual reference). |
| `examples/scrollbar_demo/` | Scrollable `ListView`, `TextArea` and `Table`. |
| `examples/stage/` | A single control family (buttons) staged on its own. |
| `examples/eml_demo/` | An EML + ECSS app ("Silver Tasks"); the window comes from `ui/tasks.eml`. |
| `examples/eml_test/` | Headless EML/ECSS checks (no window, no natives). |
| `example/` | The HTML/CSS visual reference (`index.html`, `styles.css`, reference PNGs). |
| `build/` | Build output: `gui.qs` and demo binaries. |

## Building

The library is built with the Silver compiler (`silverc`, the Rust bootstrap
compiler in [`silverc-rs`](../silverc-rs)) from a `.srp` manifest.

```powershell
# from the repository root
silverc gui.srp --os WINDOWS     # -> build/gui.qs
```

`gui.srp` imports two sibling bundles, so both must be built first:

```powershell
silverc ../vulkan-silver/vulkan.srp --os WINDOWS   # -> ../vulkan-silver/build/vulkan.qs
silverc ../ecss/ecss.srp --os WINDOWS               # -> ../ecss/build/ecss.qs
```

### Vendored dependencies

A manifest may not name a path outside its own project root, so a project
that consumes a bundle built elsewhere vendors that bundle under its own
folder. This repository keeps those copies in `build/`, and `v0711_gui.srp`
points at them:

```powershell
Copy-Item ../vulkan-silver/build/vulkan.qs build/vulkan.qs -Force
Copy-Item ../ecss/build/ecss.qs          build/ecss.qs  -Force
silverc v0711_gui.srp --os WINDOWS       # -> build/gui.qs
```

Both manifests produce a byte-identical `build/gui.qs`; `v0711_gui.srp` is the
one that builds with the vendored layout. The example manifests use the
same `deps/` convention, pointing at `deps/vulkan.qs`, `deps/ecss.qs` and
`deps/gui.qs` inside each example folder.

> **Compiler note.** Building the library bundle works with current
> `silverc`. *Consuming* a bundle that declares native imports is currently
> broken in the newest `silverc` builds (`Type mismatch: expected 'an int',
> found 'a string'` while linking `vulkan.qs`). Bisecting `silverc-rs`
> against this failure puts the regression at commit `5b729e93`
> ("Fix hard-probe type gaps, unserved calls and stdlib parsing",
> 2026-11-29); builds from `46841d7a` and earlier link `vulkan.qs` fine.
> See [Status](#status).

## Using the library

A consumer declares the bundles under `imports`, declares the native modules
they need, and imports the module by name:

```srp
{
    name: "my_app",
    entry: "main.sr",
    sources: [ "main.sr" ],
    output: "build/my_app.exe",
    imports: [
        "deps/vulkan.qs",
        "deps/ecss.qs",
        "deps/gui.qs"
    ],
    nativeModules: [
        { module: "vulkan1", windows: "vulkan-1.dll", linux: "libvulkan.so.1" }
    ]
}
```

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
    home.append(btn);

    win.showView(home);
    win.show();
    app.run();
}
```

Two rules from the language shape the API:

- **Event handlers are `void ()`** — no arguments. A handler reads the
  control's state (`checked()`, `selected()`, `text()`, `value()`) instead of
  receiving a payload.
- **`gui.qs` draws, the consumer owns the window.** The library never touches
  a native window; the consumer creates the native handle and pumps the
  present loop. `examples/basic_demo/demo.sr` is the reference for that.

## EML markup

Describe the window in markup, style it with a stylesheet, and write the
behaviour as plain Silver functions:

```eml
Window (Logic = "app.sr", StyleSheet = "app.ecss", Title = "Demo") {
    Button (OnClick = "FunctionName", Text = "Go", Class = "X");
    ProgressBar (Name = "ProgressBar1", Width = 200, Height = 8);
}
```

```ecss
.X { size: 200, 50; location: 0, 0; }
Window { ProgressBar { size: 100%, 8; } }
```

```silver
void FunctionName() {
    ProgressBar1().setValue(ProgressBar1().value() + 10);
}
```

`emlc` reads the markup, follows `Logic` to the code-behind file, and writes
the generated binding module next to it:

```powershell
tools/emlc/build/emlc.exe ui/app.eml      # writes src/app_eml.sr
```

The generated module embeds the markup and stylesheet, builds the window once,
binds every handler, and emits one typed accessor per named control
(`ProgressBar ProgressBar1()`). Re-run `emlc` whenever the markup changes.

See `EML.md` for the full syntax, the element list, layout rules and the `Ui`
API.

## Examples

| Example | What it shows |
| --- | --- |
| `examples/basic_demo` | The high-level consumer shape: window, three views, core widgets, theme toggle. |
| `examples/gallery` | The full controls gallery — the visual reference, implemented natively. |
| `examples/scrollbar_demo` | Scrollable `ListView`, `TextArea` and `Table`. |
| `examples/stage` | One control family staged on its own. |
| `examples/eml_demo` | An EML + ECSS app; the window is described in `ui/tasks.eml`. |
| `examples/eml_test` | Headless checks for the EML runtime and the ECSS bridge. |

To rebuild one, vendor the three bundles it links against into that
example's `deps/` folder and build it:

```powershell
cd examples/eml_test
Copy-Item ../../build/vulkan.qs deps/vulkan.qs -Force
Copy-Item ../../build/ecss.qs   deps/ecss.qs   -Force
Copy-Item ../../build/gui.qs     deps/gui.qs     -Force
silverc eml_test.srp --os WINDOWS
build/eml_test.exe          # exit 0 means every check held
```

## Status

Verified on Windows with `silverc` 0.7.11:

| Check | Result |
| --- | --- |
| `gui.qs` builds (32 modules) | passes |
| `eml_test` builds and runs | 110 of 174 checks pass |
| `emlc` builds and regenerates the demo bindings | passes |

Three known issues, none of them in this repository's own sources:

1. **The stylesheet parser does not split a sheet into rules.** Under the
   current compiler the whole sheet is consumed as a *single* chunk, so the
   parser never reaches a `{` terminator and the sheet ends up with **zero**
   rules. Nothing downstream can work: no declaration ever reaches a widget,
   so `applyStyleSheet` on a code-built tree, flow layout and the
   ECSS-backed spec/example layouts all fail. That is the whole of the 64
   failing `eml_test` checks.
2. **This is a toolchain regression, not an `ecss` or `gui.qs` bug.** The
   `ecss` project's own check program fails the same way on the same
   sources (its parser checks fail while its non-parsing checks pass), and
   `ecss`'s checked-in `ecss_test.exe` — built in October, from the same
   sources — still passes 110/110 today. The regression is also present in a
   compiler rebuilt from the current `silverc-rs` HEAD, so it is not a stale
   binary. The same defect is why a freshly built `emlc` reports
   `undefined variable $pad`: `$pad: 24;` is never registered as a variable
   because the sheet is never split into statements.

   The failing read is in `EcssParser.readChunk()`, which scans for a `{` or
   `;` terminator through `charAt()`. Under the current compiler the byte
   `charAt()` computes is correct when read *inside* the method, but the
   value handed back to the *caller* is corrupted, so the scan never stops
   on a terminator and one chunk swallows the whole sheet. The `ecss`
   project owns that code; this repository only consumes it.
3. **`examples/eml_demo` does not compile from source** (`unknown method
   "runUi"` — the generated module's import of the host module does not
   resolve in the current compiler). The checked-in `eml_demo.exe` is
   unaffected: it runs its `--check` mode successfully with 8 bindings,
   0 unbound, 0 errors, exit 0.

The already-built `emlc.exe` in `tools/emlc/build/` still regenerates the
demo bindings correctly.

## Documentation

- `SPEC.md` — the contract: public API, look and theme rules, layout, the
  module map, milestones and the settled language findings.
- `EML.md` — the EML markup reference.
- `examples/gallery/GALLERY_SPEC.md` — the gallery's visual reference: the
  palette roles, metrics and the primitives each control is built from.
