# GALLERY_SPEC — build-ready reconstruction of the `gui.qs` visual reference

Normative description of `vulkan-gui-silver/example/` (`index.html` +
`styles.css` + `gallery-light.png` / `gallery-dark.png`) as a **native
Silver + Vulkan** screen. Nothing in this document is a CSS rule. Every
element is described with the four primitives a Vulkan GUI already draws:

| Primitive | Meaning |
|---|---|
| **FILL** `rect(x,y,w,h) r=<radius> colour=<role>` | filled rounded rect (r=0 -> sharp) |
| **STROKE** `rect(...) r=<radius> w=1 colour=<role>` | 1-px rounded-rect outline, drawn *inside* the box |
| **TEXT** `"literal" size=<px> weight=<400/600/700> colour=<role>` | one text run, left/centre/right anchored |
| **SHADOW** `dy=<px> blur=<px> colour=<rgba>` | soft drop shadow behind a rounded-rect silhouette |

Everything is **fully opaque**: no panel, bar, menu, popup or tooltip uses
alpha < 1. The only alpha in the whole design is (a) drop shadows and
(b) the 45 % disabled-button blend. There is no blur, no backdrop filter,
no translucency.

Layout numbers are **logical (CSS) pixels**. The reference PNGs are
2560x5312 device pixels captured at device-scale 2, i.e. **1280 x 2656
logical px**. Divide any pixel coordinate you measure in the PNG by 2 to
get the numbers in this document.

---

## 1. Palette

Values are 8-bit RGB triples, alpha 255 everywhere. Both themes carry the
same 15 roles; a control never names a channel, it names a role.

### 1.1 Light theme

| Role | RGB | Hex | Used for |
|---|---|---|---|
| `bg` | (239, 241, 244) | #EFF1F4 | desktop backdrop, window body behind the cards |
| `surface` | (255, 255, 255) | #FFFFFF | menu bar, title bar, toolbar, cards, text fields, popups, footer |
| `surface-2` | (231, 233, 237) | #E7E9ED | inset areas: segmented-strip trough, Box demo, list panels, table header, tab page, default button fill, sheet headers |
| `bg-border` | (211, 214, 219) | #D3D6DB | outline of anything filled with `bg` (the window frame) and of `code` chips |
| `sf-border` | (220, 223, 228) | #DCDFE4 | outline of anything filled with `surface` or `surface-2` (almost every border in the design) |
| `text` | (32, 32, 39) | #202027 | primary text |
| `text-dim` | (111, 111, 120) | #6F6F78 | captions, hints, field labels, table headers, status bar, footer body |
| `accent` | (10, 108, 214) | #0A6CD6 | primary fill: selection, slider fill, primary button, logo dot, app icon; checked-checkbox tick |
| `accent-hi` | (53, 137, 227) | #3589E3 | outline of anything filled with `accent`; checked-checkbox 2px outline; top of the ImageView banner |
| `accent-ink` | (255, 255, 255) | #FFFFFF | text/glyphs on top of `accent` or `danger` |
| `danger` | (245, 99, 89) | #F56359 | close traffic light, Delete button, invalid-field outline |
| `warn` | (240, 180, 41) | #F0B429 | minimise traffic light, SVG triangle |
| `ok` | (43, 184, 77) | #2BB84D | zoom traffic light, ON toggle track, battery fill, canvas rounded rect, SVG circle, indeterminate progress fill |
| `track` | (208, 209, 216) | #D0D1D8 | slider track, progress-bar trough, OFF toggle track |
| `code-bg` | (231, 233, 237) | #E7E9ED | fill of inline `code` chips (identical to `surface-2` in this theme) |
| `shadow` | rgba(0,0,0,0.18) | — | dy 12, blur 32, spread 0 |

### 1.2 Dark theme

| Role | RGB | Hex |
|---|---|---|
| `bg` | (30, 30, 36) | #1E1E24 |
| `surface` | (46, 46, 53) | #2E2E35 |
| `surface-2` | (37, 37, 44) | #25252C |
| `bg-border` | (60, 60, 68) | #3C3C44 |
| `sf-border` | (65, 65, 74) | #41414A |
| `text` | (243, 243, 246) | #F3F3F6 |
| `text-dim` | (155, 155, 164) | #9B9BA4 |
| `accent` | (47, 139, 242) | #2F8BF2 |
| `accent-hi` | (90, 165, 245) | #5AA5F5 |
| `accent-ink` | (255, 255, 255) | #FFFFFF |
| `danger` | (244, 110, 102) | #F46E66 |
| `warn` | (242, 207, 61) | #F2CF3D |
| `ok` | (56, 196, 94) | #38C45E |
| `track` | (74, 74, 82) | #4A4A52 |
| `code-bg` | (37, 37, 44) | #25252C (identical to `surface-2`) |
| `shadow` | rgba(0,0,0,0.55) | dy 12, blur 32, spread 0 |

### 1.3 Border rule (normative)

A control's outline is **a lighter shade of its own fill**, never a fixed
high-contrast colour:

* fill `bg` -> stroke `bg-border`
* fill `surface` or `surface-2` -> stroke `sf-border`
* fill `accent` -> stroke `accent-hi`
* fill `danger` -> stroke `danger` (self; the Delete button has no lighter ring)
* fill `code-bg` -> stroke `bg-border` (the one deliberate exception; verified in the PNG)

### 1.4 Verification against the PNGs

Every value above was read straight out of the reference renders, not
copied from the stylesheet alone. Pixels sampled (logical coords):

| Role | Light sample | Dark sample |
|---|---|---|
| `bg` | (5, 5) -> (239,241,244) | (5, 5) -> (30,30,36) |
| `surface` | (200, 400) card interior -> (255,255,255) | (200, 400) -> (46,46,53) |
| `surface-2` | (640, 160) segment trough -> (231,233,237) | (640, 160) -> (37,37,44) |
| `bg-border` | (640, 2496) window bottom frame -> (211,214,219) | (640, 86) -> (60,60,68) |
| `sf-border` | (52, 34) menu-bar frame -> (220,223,228) | (50, 40) -> (65,65,74) |
| `text` | (640, 110) title glyph -> (32,32,39) | (640, 110) -> (243,243,246) |
| `text-dim` | (640, 2550) footer body -> (111,111,120) | (640, 2550) -> (155,155,164) |
| `accent` | (70, 50) logo dot -> (10,108,214) | (70, 50) -> (47,139,242) |
| `accent-hi` | (500, 702) primary-button outline -> (53,137,227) | (500, 702) -> (90,165,245) |
| `danger` | (71, 110) traffic light 1 -> (245,99,89) | (71, 110) -> (244,110,102) |
| `warn` | (91, 110) traffic light 2 -> (240,180,41) | (91, 110) -> (242,207,61) |
| `ok` | (111, 110) traffic light 3 -> (43,184,77) | (111, 110) -> (56,196,94) |
| `track` | (780, 1345) progress trough -> (208,209,216) | (780, 1345) -> (74,74,82) |
| `code-bg` | (140, 2550) footer chip -> (231,233,237); chip outline (140, 2542) -> (211,214,219) | — |
| `accent-ink` | white knob on toggle, glyphs on `accent`/`danger` | same |

`src/theme.sr` already stores all of these except `code-bg` (which equals
`surface-2` in both themes) and the shadow parameters.

---

## 2. Metrics

### 2.1 Corner radii

| Name | Value | Applies to |
|---|---|---|
| `radius` (theme default) | **8** | buttons, text fields, Box demo, list panels, table wrappers, tab pages, dropdown field + list, calendar popup, colour popup, canvas override to 0 |
| `radius` switcher values | **0 / 4 / 8 / 10 / 16** | the Radius segmented control re-skins every control that has no per-control override; 8 is the shipped default |
| `radius-window` | **14** | the window frame |
| `radius-card` | **12** | menu bar, gallery cards, view-pane strip, modal, footer |
| `radius-pill` | **999** (clamp to half the short side) | toggle pill, slider track/fill, progress bar, hue slider, toast |
| small-control radius | **7** | menu-bar menu buttons, drop-down menu items, window action buttons, segment buttons, tab buttons, list rows, dropdown-list rows |
| chip / small-field radius | **6** | `code` chips, checkbox square, tree selection pill, colour swatch, name box, formula value box, time-stepper buttons |
| app icon | **5** | 18x18 title-bar app icon; also the colour-swatch inner fill |
| circle | **50 %** | traffic lights, radio dot, slider thumb, toggle knob, hue thumb, SV dot, logo dot |
| calendar nav / day buttons | **8** | |
| colour-preview square | **7** | |

Square-by-construction (radius 0 unless the caller rounds them):
**HorizontalLine, Canvas, Label, SVGView**, and all table/sheet grid lines.

### 2.2 Type scale

Line height is **1.45 x font size** everywhere (verified: a 13.5 px field
measures 35 px tall = 19.575 line + 14 padding + 2 border).

| Size | Weight | Used for |
|---|---|---|
| 19 px | 400 | Font card's specimen line ("Agile fox 0123456789") |
| 14 px | 400 | body default; plain/link Label; view-pane `h3` |
| 13.5 px | 600 | window title |
| 13.5 px | 400 | buttons, text fields, list rows, checkbox/radio/toggle labels, dropdown field/rows |
| 13 px | 700 | card titles (`h2`) — the class-name spans are 700, the connective text 400 |
| 13 px | 400 | tab strip labels, tab page body, table body cells, view-pane `p`, modal body, toast, calendar title (600) |
| 12.5 px | 400 | segment buttons, Box demo body, footer, sheet cells, formula bar, calendar Done / colour Done |
| 12 px | 400 | card subtitles, hints, field labels, toolbar group labels, status bar, tooltip bubble, `code` chips (mono), table header cells (600), ImageView caption |
| 11.5 px | 600 | sheet column/row headers (mono for the name box) |
| 11 px | 700 | the "S" glyph inside the title-bar app icon |
| 10.5 px | 400 | calendar day-of-week header row |

Two families: a **UI sans** (system face) and a **monospace** face. The
mono face is used for `code` chips, the spreadsheet name box, the `fx`
marker (italic) and the formula value.

### 2.3 Spacing constants

| Constant | Value |
|---|---|
| page width | 1280 |
| page height (this content) | 2656 |
| desktop padding | 28 top, 16 left/right, 64 bottom |
| content column max width | 1180 (centred -> x 50 .. 1230) |
| menu bar padding | 7 vertical, 14 horizontal; item gap 4; logo right margin 8 |
| menu bar -> window gap | 14 |
| window frame border | 1 |
| title bar padding | 10 vertical, 14 horizontal; column template 90 / flex / 90 |
| toolbar padding | 12 vertical, 18 horizontal; group gap 18 across, 10 down; label->control gap 8 |
| view-pane strip padding | 14 top / 18 sides / 4 bottom around the panel; panel padding 14 vertical, 16 horizontal |
| gallery padding | 14 top, 18 sides, 20 bottom |
| gallery grid gap | 14 |
| gallery columns | 3 x **371.33** wide (auto-fill, min 330, 3 fit in 1142) |
| card padding | 14 top, 16 left/right, 16 bottom |
| card border | 1 |
| card title -> subtitle gap | 2 |
| card subtitle -> content gap | 12 |
| vertical stack gap inside a card | 10 |
| horizontal row gap inside a card | 8 |
| label -> field gap inside a field group | 4 |
| footer top margin | 14; padding 12 vertical, 16 horizontal |

### 2.4 Control sizes (all verified in the PNG)

| Control | Size |
|---|---|
| traffic light | 12 dia., gap 8, first centre at x 71 |
| title-bar app icon | 18 x 18, r 5 |
| window action button | height 25.4 (17.4 line + 6 pad + 2 border), padding 3/9, gap 6, r 7 |
| segmented strip | height 32 (2 border + 4 padding + 26 button) |
| segment button | height 26, padding 4/12, gap 2, r 7 |
| button (`.btn`) | height 35.5, padding 7/16, r = theme radius |
| icon button | height 35.5, padding 6/10, 15 x 15 glyph |
| text field / dropdown field / date field | height 35.5, padding 7/10 |
| text area | min height 74 |
| checkbox square | 19 x 19, r 6; unchecked FILL `surface-2` STROKE `sf-border`; checked same fill with 2px `accent-hi` outline; tick is the classic asymmetric `accent` check A(4,8)->elbow(7,13)->C(14,4), thin 2 px bars with square terminals (each bar offset perpendicular to its own direction) |
| radio dot | 19 x 19 circle; selected inner disc inset 4 |
| toggle pill | 46 x 27, r pill; knob 21 dia. at inset 2 (left 2 off, left 21 on) |
| slider strip | 26 tall; track 6 tall at y offset 10; thumb 20 dia. centred on y offset 13 |
| progress bar | 10 tall, r pill |
| list panel | padding 4, row height 31.6 (19.575 line + 12 pad), r = theme radius, max height 150 with scroll |
| tab strip | height 34.9 (2 border + 4 padding + 28.9 button); button padding 5/14, r 7 |
| tab page | padding 10/12, r = theme radius |
| record table | header row 32.4, body row 33.9, cell padding 7/10, 1-px `sf-border` line under every row except the last |
| spreadsheet formula bar | 37 tall; name box 22.7 tall (padding 2/6, r 6); value box 24.1 tall (padding 2/8, r 6) |
| spreadsheet header row | 29.7 tall (padding 6/4) |
| spreadsheet cell | 31.1 tall (padding 6/8); row-header column 34 wide; 4 data columns 140.45 wide each |
| colour trigger swatch | 34 x 34, r 8, 2-px inset, inner fill r 5 |
| colour preset swatch | 22 x 22, r 6, gap 8 |
| canvas demo | 110 tall, r 0, 22-px grid |
| image view | 110 tall |
| SVG view | 110 tall, **272 wide** (intrinsic 200:80 ratio at 108 content height -> 270 + 2 border), left-aligned |
| `code` chip | 18 tall (14 glyph box + 1/1 padding + 2 border), padding 1/6, r 6 |
| battery | 26 x 12, r 4, 1-px `text-dim` outline, inner fill `ok` inset 2/4/2/2, r 2 |

### 2.5 Shadows

| Element | Shadow |
|---|---|
| menu bar, window, footer, drop-down menu, dropdown list, calendar popup, colour popup, modal | dy 12, blur 32, colour `shadow` |
| slider thumb, hue thumb | dy 1, blur 4, rgba(0,0,0,0.30) |
| toggle knob | dy 1, blur 3, rgba(0,0,0,0.30) |
| SV cursor dot | 1-px ring rgba(0,0,0,0.35) + dy 1, blur 3, rgba(0,0,0,0.40) |

### 2.6 State treatments

| State | Treatment |
|---|---|
| hover (button / calendar nav / stepper / swatch) | fill brightened ~4-6 % |
| hover (list row / sheet cell / menu item) | fill swaps to `surface` (list) or `surface-2` (menu, sheet, dropdown row) |
| pressed (button) | label shifts down 1 px |
| disabled | whole control drawn at 45 % opacity over its background |
| focus ring | 2-px `accent` ring, offset 0 for fields, +2 for checkbox/radio/toggle/slider, -2 inset for sheet cells and calendar days |
| invalid field | outline swaps to `danger` |
| open dropdown / picker | field outline swaps to `accent-hi` |

---

## 3. Page structure, top to bottom

All rectangles are logical px, `x0 .. x1 / y0 .. y1`, measured from the
reference render. The layout is identical in both themes.

```
y    0 .. 28      desktop backdrop padding                    FILL bg
y   28 .. 72      MENU BAR          x  50 .. 1230   h 44      FILL surface, STROKE sf-border, r 12, SHADOW
y   72 .. 86      gap
y   86 .. 2497    WINDOW            x  50 .. 1230   h 2411    FILL bg,      STROKE bg-border, r 14, SHADOW
     y   87 ..  133.5   title bar                             FILL surface, 1-px sf-border bottom edge
     y  133.5 .. 190.5  toolbar                               FILL surface, 1-px sf-border bottom edge
     y  205 ..  278     view-pane strip  x 69 .. 1211         FILL surface, STROKE sf-border, r 12
     y  296 ..  605     card row 1                            h 309
     y  619 .. 1082     card row 2                            h 463
     y 1096 .. 1588     card row 3                            h 492
     y 1602 .. 1908     card row 4 (wide)                     h 306
     y 1922 .. 2284     card row 5                            h 362
     y 2298 .. 2476     card row 6                            h 178
y 2497 .. 2511    gap
y 2511 .. 2592    FOOTER            x  50 .. 1230   h 81      FILL surface, STROKE sf-border, r 12, SHADOW
y 2592 .. 2656    desktop backdrop padding
```

Gallery column x-ranges (all rows): **col 1 = 69 .. 440.33**,
**col 2 = 454.33 .. 825.67**, **col 3 = 839.67 .. 1211**.
Cards in the same row are **stretched to the tallest card in that row** —
the row height is set by one card and the others are padded out with
empty space at the bottom. That is why several cards show a large blank
tail (see per-row notes below).

### 3.1 Menu bar (y 28 .. 72)

Left to right, all vertically centred, item gap 4:

1. **Logo** — 10 dia. circle FILL `accent` at x 65..75, then 6 px gap, then
   TEXT `"Silver"` 14 px weight 700 colour `text`; 8 px right margin.
2. **Menu buttons** `File`, `Edit`, `View`, `Window` — TEXT 14 px colour
   `text`, hit box padding 4/10, r 7. Resting state has **no fill**; hover
   fills `surface-2`.
3. **Spacer** — pushes the status cluster to the trailing edge.
4. **Status cluster**, gap 12, colour `text-dim`, 13 px, ending at x 1215:
   TEXT `"Wi-Fi"`; then TEXT `"100%"` + battery pictogram; then TEXT `"09:41"`.
   Battery: 26 x 12 STROKE `text-dim` r 4, inner FILL `ok` r 2 inset
   (2 top, 4 right, 2 bottom, 2 left).

Each menu button owns a **drop-down panel** that is *closed* in the
reference render (see 6.1 for its full spec).

### 3.2 Window chrome

**Title bar** y 87 .. 133.5, three columns inside 14-px side padding:

* **Traffic lights** (left, 90-px column): three 12-dia. circles at
  x 65, 85, 105 (gap 8), centre y 110. Colours in order
  `danger`, `warn`, `ok`. Decorative — no glyphs inside.
* **Title** (centre, flexible column, content centred on x 640):
  18 x 18 r 5 FILL `accent` app icon with TEXT `"S"` 11 px weight 700
  colour `accent-ink`; 8 px gap; TEXT `"Silver App — controls gallery"`
  13.5 px weight 600 colour `text`. The Title switcher re-anchors this
  block to the left edge (x 65) or the right edge (x 1125) of the middle
  column.
* **Window buttons** (right, 90-px column, right-aligned at x 1215, gap 6):
  three 25.4-tall buttons FILL `surface-2` STROKE `sf-border` r 7 with
  TEXT 12 px colour `text-dim` (hover -> `text`) reading
  `"–"` (en dash) at x 1123..1149, `"+"` at 1155..1182, `"×"` at 1188..1215.

**Toolbar** y 133.5 .. 190.5, FILL `surface`, 1-px `sf-border` bottom edge.
Four groups laid out left to right from x 69 with an 18-px gap between
groups and an 8-px gap between a group label and its strip:

| Group | Label (12 px `text-dim`) | Strip x-range | Segments | Pressed |
|---|---|---|---|---|
| View | `View` | 104 .. 300 | `Home`, `Settings`, `About` | Home (x 107..165) |
| Theme | `Theme` | 364 .. 475 | `Light`, `Dark` | Light (x 367..419) |
| Radius | `Radius` | 536 .. 720 | `0`, `4`, `8`, `10`, `16` | 8 (x 605..636) |
| Title | `Title` | 770 .. 943 | `Left`, `Center`, `Right` | Center (x 822..884) |

Segmented strip drawing: FILL `surface-2`, STROKE `sf-border`, r 9,
inner padding 2, segment gap 2. A pressed segment is FILL `surface` +
1-px inset STROKE `sf-border`, r 7. An unpressed segment has no fill.
Labels 12.5 px colour `text`.

> **Reference-render caveat:** `gallery-dark.png` was produced by forcing
> the theme attribute only, so its Theme strip still shows `Light`
> pressed. In the Silver app the pressed Theme segment MUST follow the
> live theme (`Dark` pressed in the dark render).

### 3.3 View-pane strip (y 205 .. 278, x 69 .. 1211)

FILL `surface`, STROKE `sf-border`, r 12, padding 14/16. Shows exactly one
of three panes; **Home** is active in the reference. Each pane is a title
line (14 px weight 700 colour `text`) with inline `code` chips, then a
body paragraph (13 px colour `text-dim`, also with inline chips), 4 px
apart. Strip height 73 with the Home pane.

---

## 4. Card catalogue

14 cards, in document order. Each entry gives grid position, the exact
title/subtitle wording, and the contents top to bottom.

Card shell (identical for all 14): FILL `surface`, STROKE `sf-border`,
r 12 (`radius-card`), padding 14 top / 16 sides / 16 bottom. Title is a
13 px line where class names are weight 700 colour `text` and the
connective punctuation is weight 400; subtitle is 12 px colour `text-dim`
with a 12-px gap below it.

### Row 1 (y 296 .. 605, height set by card 1)

#### Card 1 — Color (col 1)
* Title: `Color` + ` + ` + chip `rgb()` + ` / ` + chip `rgba()`
* Subtitle: `color.sr — borders are a lighter shade of their own fill (S5).`
* Six swatch rows, 10 px apart, each: 30 x 22 r 6 FILL <sample> STROKE
  `sf-border`; 10 px gap; TEXT role name 12.5 px `text`; 10 px gap; `code` chip.

  | Swatch fill | Label | Chip | Trailing text |
  |---|---|---|---|
  | #EFF1F4 | `background` | `#EFF1F4` | |
  | #202027 | `foreground` | `#202027` | |
  | #0A6CD6 | `accent` | `#0A6CD6` | |
  | #FFFFFF | `surface` | `#FFFFFF` | |
  | #3C3C44 | `border` | `#3C3C44` | `on dark` |
  | #6F6F78 | `textDim` | `#6F6F78` | |

  These six literal colours are **fixed sample chips**, not theme roles —
  they stay the same in the dark render.
* Hint (12 px `text-dim`, wraps to 2 lines):
  `Draw sites read ` + chip `currentTheme()` + ` — never hardcoded RGB literals.`

#### Card 2 — Font (col 2)
* Title: `Font` + chip `("SF Pro", 13)`
* Subtitle: `font.sr — bold / italic flags, sized typeface runs.`
* Stack, 10 px apart:
  1. TEXT `Agile fox 0123456789` 19 px colour `text`
  2. TEXT `Bold semibold title` 14 px weight 700, then ` · `, then
     `italic emphasis` 14 px italic
  3. TEXT `12px secondary / caption — ` 12 px `text-dim` + chip `setBold()` + ` · ` + chip `setItalic()`
* Blank tail down to y 605.

#### Card 3 — Theme (col 3)
* Title: `Theme` + ` Dark / Light`
* Subtitle: `theme.sr — ` + chip `themeDark()` + ` · ` + chip `themeLight()` + ` · ` + chip `setTheme()` + `.` (wraps to 2 lines)
* Row (8 px gap): default button `Light`, default button `Dark`
* Hint: `Same pixels everywhere: metrics come from theme data, no per-frame OS queries.` (2 lines)
* Blank tail.

### Row 2 (y 619 .. 1082, height set by card 6)

#### Card 4 — Box / Label / Canvas (col 1)
* Title: `Box` + ` · ` + `Label` + ` · ` + `Canvas`
* Subtitle: `box.sr · label.sr · canvas.sr — plain label vs link label.`
* Stack, 10 px apart:
  1. **Box demo** y 684 .. 743: FILL `surface-2`, STROKE `sf-border`,
     r = theme radius, padding 10/12, TEXT
     `Box — generic rounded container for grouping controls.` 12.5 px
     `text-dim` (wraps to 2 lines).
  2. **Label row** (8 px gap): TEXT `Plain label text` 14 px `text`;
     TEXT `Link label (onLinkOpen)` 14 px colour `accent` with a 1-px
     underline in `accent`.
  3. **Canvas** y 783 .. 893, full content width, height 110, **r 0**,
     STROKE `sf-border`. Interior: FILL `surface-2` overlaid with a 22-px
     grid of 1-px `sf-border` lines starting at the interior origin
     (horizontal lines at +0, 22, 44, 66, 88; vertical lines at +0, 22, ...).
     On top: a 64-dia. circle FILL `accent` at interior offset (18, 22),
     and a 120 x 40 r 8 rounded rect FILL `ok` at interior offset (100, 34).
  4. Hint: `Canvas ` + chip `onDraw` + ` handler re-issues vulkan.qs draws. ` +
     chip `HorizontalLine` + ` below is a sharp 1-px element:` (2 lines)
  5. **HorizontalLine** at y 958: a sharp 1-px `sf-border` line spanning
     the content width, with 10 px of space above and below.
* Blank tail.

#### Card 5 — Button / ClipboardCopyControl (col 2)
* Title: `Button` + ` · ` + `ClipboardCopyControl`
* Subtitle: `button.sr · clipboard.sr — ` + chip `onClick` + ` / one-shot ` + chip `copy()` + ` + ` + chip `onCopy` + `.` (2 lines)
* **Button row**, gap 8, wraps to two lines (three buttons then one):
  * `Click Me` — FILL `accent`, STROKE `accent-hi`, TEXT `accent-ink`
  * `Cancel` — FILL `surface-2`, STROKE `sf-border`, TEXT `text`
  * `Delete` — FILL `danger`, STROKE `danger`, TEXT white
  * `Disabled` — the default treatment drawn at 45 % opacity
    (measured blend on white: (244,245,246))
* Hint: `Clipboard: one-shot copy, no monitoring.`
* **Clipboard row**, gap 8: a read-only text field filling the remaining
  width with value `hello silver 🦊`, plus a square-ish icon button
  (padding 6/10) whose glyph is a 15 x 15 two-sheet "copy" outline drawn
  as 1.5-px strokes in the current text colour (a 9 x 9 r 2 front sheet
  offset over a partial back sheet).
* Hint: `Press Copy — reads ` + chip `text()` + ` inside the handler.`
  (after a successful copy this line becomes `Copied — onCopy fired.`)
* Blank tail.

#### Card 6 — TextBox / TextArea (col 3) — **tallest in row 2**
* Title: `TextBox` + ` kinds · ` + `TextArea`
* Subtitle: `textinput.sr — kind is a whole-string check: text / password / email / numeric.` (2 lines)
* Five field groups, 10 px apart; each is a 12 px `text-dim` label, 4 px
  gap, then a full-width field (FILL `surface`, STROKE `sf-border`,
  r = theme radius, padding 7/10, TEXT 13.5 px `text`):

  | Label | Field | y-range | Value |
  |---|---|---|---|
  | `text` | text | 723 .. 759 | `Silver App` |
  | `password (masked via atlas glyphs)` | password | 790 .. 826 | six bullet glyphs masking `s3cret` |
  | `email (validated on submit)` | email, **invalid** | 857 .. 893 | `not-an-email`, outline `danger` |
  | `numeric (digits filtered)` | numeric | 924 .. 960 | `42` |
  | `TextArea (onChange)` | text area | 991 .. 1065 | `Multi-line notes…` |

  The text area is 74 tall and carries a small resize-grip mark in its
  bottom-right corner in the reference (browser affordance — **do not**
  reproduce it).

### Row 3 (y 1096 .. 1588, height set by card 9)

#### Card 7 — CheckBox / RadioButton / ToggleSwitch (col 1)
* Title: `CheckBox` + ` · ` + `RadioButton` + ` · ` + `ToggleSwitch`
* Subtitle: `toggle.sr — custom div builds (no native inputs); handlers read ` + chip `checked()` + ` / ` + chip `selected()` + ` / ` + chip `on()` + `.` (2 lines)
* Stack, 10 px apart:
  1. Checkbox **checked**, box x 86..105 y 1179..1198: FILL `surface-2`,
     STROKE `accent-hi` 2px, r 6, `accent` tick; 10 px gap; TEXT
     `Enable notifications ` 13.5 px + chip `onChange`
  2. Checkbox **unchecked**: FILL `surface-2`, STROKE `sf-border`;
     TEXT `Launch at login`
  3. Hint: `checked(): notifications=true, login=false`
  4. Radio group, row gap 16 across / 8 down: `Light` **selected**
     (19-dia. circle STROKE `accent`, inner disc FILL `accent` inset 4),
     `Dark`, `System` (STROKE `sf-border`, FILL `surface-2`)
  5. Hint: `selected(): Light`
  6. Toggle row, gap 8: pill x 86..132 y 1322..1349 FILL `ok` with the
     white 21-dia. knob at the right (x 108..129) + TEXT `Wi-Fi ` + chip
     `onToggle`; second toggle FILL `track` with the knob at the left +
     TEXT `Bluetooth`
  7. Hint: `on(): wifi=true, bluetooth=false`
* Blank tail.

#### Card 8 — Slider / ProgressBar (col 2)
* Title: `Slider` + ` 1-value / 2-value · ` + `ProgressBar`
* Subtitle: `slider.sr — custom div builds (no native range inputs): ` + chip `min()/max()/value()` + ` + ` + chip `value2()/dual()` + `. Drag, click, or focus + arrows.` (3 lines)
* Four field groups, 10 px apart (label 12 px `text-dim`, 4 px gap):
  1. `Volume — 65` -> 26-tall slider strip; track y 1230..1236 FILL
     `track` r pill; fill from the left to 65 % FILL `accent`; 20-dia.
     white thumb STROKE `sf-border` centred at 65 % (x ≈ 690.6) and y 1233.
  2. `Range (dual) — 20 – 80` -> track y 1291..1297; the segment between
     20 % and 80 % FILL `accent`; two white thumbs at 20 % and 80 %.
  3. `Download 65 / 100` -> 10-tall bar y 1341..1351, trough FILL `track`
     r pill, fill 65 % FILL `accent`.
  4. `Working…` -> 10-tall bar y 1385..1395, trough FILL `track`, fill
     40 % FILL **`ok`** (this is how the indeterminate state is drawn).
* Blank tail.

#### Card 9 — ListView / CheckListView / TreeView (col 3) — **tallest in row 3**
* Title: `ListView` + ` · ` + `CheckListView` + ` · ` + `TreeView`
* Subtitle: `list.sr — ` + chip `onSelect` + ` / ` + chip `onChange` + `; paths like ` + chip `src/gui.sr` + `.` (2 lines)
* Stack, 10 px apart:
  1. **ListView** y 1179 .. 1315 — panel FILL `surface-2`, STROKE
     `sf-border`, r = theme radius, padding 4; four 31.6-tall rows r 7,
     13.5 px: `Finder`, `Terminal` (**selected**: FILL `accent`, TEXT
     `accent-ink`, y 1215..1247), `TextEdit`, `Music`.
  2. **CheckListView** y 1325 .. 1429 — same panel treatment, three rows,
     each a checkbox + label: `rust-toolchain` (checked),
     `vulkan-sdk` (checked), `molten-vk (later)` (unchecked).
  3. **TreeView** — no panel, no border. 13.5 px `text`, 18-px indent per
     level, 2 px between nodes, with a marker glyph per node: a filled
     disc at depth 1 and a hollow ring at depth 2, drawn in the indent
     gutter. Nodes:
     ```
     • src
       ◦ gui.sr
       ◦ theme.sr      <- selected: pill FILL accent, r 6, padding 1/8, TEXT accent-ink
       ◦ button.sr
     • build
       ◦ gui.qs
     ```

### Row 4 (y 1602 .. 1908) — one wide card spanning all 3 columns

#### Card 10 — Table + spreadsheet sheet (**`grid-column: 1 / -1`**, x 69 .. 1211)
* Title: `Table` + chip `setColumns / addRow / cellAt` + ` · spreadsheet sheet`
* Subtitle: `list.sr — record table beside a spreadsheet-style sheet: lettered columns, numbered rows, full cell lines, name box + formula bar.`
* Two side-by-side panes, gap 12, widths in the ratio 1 : 1.2 ->
  **record table x 86 .. 584 (498)**, **sheet x 596 .. 1194 (598)**.

**Record table** — wrapper STROKE `sf-border`, r = theme radius, no fill.
Three columns (`Name`, `Size`, `Kind`), header row FILL `surface-2`,
12 px weight 600 colour `text-dim`, height 32.4 (y 1667..1700). Body rows
33.9 tall, 13 px colour `text`, cell padding 7/10, each closed by a 1-px
`sf-border` line (the last row has none):

| y | Name | Size | Kind |
|---|---|---|---|
| 1700..1734 | `gui.sr` | `4 KB` | `facade` |
| 1734..1767 **selected** | `theme.sr` | `9 KB` | `look data` (whole row FILL `accent`, TEXT `accent-ink`) |
| 1768..1801 | `button.sr` | `6 KB` | `widget` |

**Spreadsheet sheet** — outer STROKE `sf-border`, r = theme radius,
FILL `surface`, clipped corners.
* **Formula bar** y 1667 .. 1705: FILL `surface-2`, 1-px `sf-border`
  bottom edge, padding 6/8, gap 8. Contents: name box (min width 36,
  centred, mono 11.5 px, FILL `surface`, STROKE `sf-border`, r 6,
  padding 2/6) reading `B2`; the italic mono marker `fx` 12 px colour
  `text-dim`; the value box (fills the rest, FILL `surface`,
  STROKE `sf-border`, r 6, padding 2/8) reading `9 KB`.
* **Header row** y 1705 .. 1735, 29.7 tall: FILL `surface-2`,
  mono/UI 11.5 px weight 600 colour `text-dim`, centred, each cell closed
  by 1-px `sf-border` lines on the right and bottom. Cells: empty corner
  (34 wide), `A`, `B`, `C`, `D`.
* **Five data rows** 31.1 tall each (y 1735, 1766, 1797, 1828, 1859), each
  starting with a `surface-2` row-header cell showing `1`..`5`, then four
  12.5 px cells padded 6/8 with 1-px `sf-border` right and bottom lines.

  | Row | A | B | C | D |
  |---|---|---|---|---|
  | 1 | `gui.sr` | `4 KB` | `facade` | `src` |
  | 2 | `theme.sr` | `9 KB` **selected** | `look data` | `src` |
  | 3 | `button.sr` | `6 KB` | `widget` | `src` |
  | 4 | `slider.sr` | `7 KB` | `widget` | `src` |
  | 5 | `canvas.sr` | `3 KB` | `view` | `src` |

  The selected cell (B2 only — a **single cell**, not the row) is
  FILL `accent`, TEXT `accent-ink` weight 600. Column widths: row header
  34, then 4 x 140.45.

### Row 5 (y 1922 .. 2284, height set by card 12)

#### Card 11 — TabControl / TabView (col 1)
* Title: `TabControl` + ` + ` + `TabView`
* Subtitle: `tab.sr — page host driven by the tab strip (` + chip `onTabChange` + `).`
* **Tab strip** y 1988 .. 2023, width fits its content: FILL `surface-2`,
  STROKE `sf-border`, r 9, padding 2, gap 2. Buttons 13 px, padding 5/14,
  r 7: `General` (**active**: FILL `surface` + 1-px inset `sf-border`),
  `Display`, `Sound`.
* **Tab page** y 2031 .. 2071, 8 px below the strip: FILL `surface-2`,
  STROKE `sf-border`, r = theme radius, padding 10/12, TEXT 13 px.
  Active page text: `General page — language, appearance, sidebar size.`
  (Hidden pages: `Display page — brightness slider lives in Sliders.`
  where `Sliders` is an accent-coloured underlined link, and
  `Sound page — output volume + alert tone.`)
* Blank tail.

#### Card 12 — DropDownSelector / ColorPicker / DateTimePicker (col 2) — **tallest in row 5**
* Title: `DropDownSelector` + ` · ` + `ColorPicker` + ` · ` + `DateTimePicker`
* Subtitle: `dropdown_selector.sr · picker.sr — modern custom div select (read-only press-to-pick field, not a menu bar).` (2 lines)
* Three field groups, 10 px apart:
  1. Label `Output device`; **dropdown field** y 2029 .. 2065 full width,
     FILL `surface`, STROKE `sf-border`, r = theme radius, padding 7/10,
     TEXT `Built-in Speakers` 13.5 px left, and on the right an 8 x 8
     chevron drawn as two 2-px strokes in `text-dim` pointing down
     (rotates 180 deg when open). Hint: `selected(): Built-in Speakers`.
  2. Label `Accent color (` + chip `picked()` + `)`; a row (gap 8) of a
     34 x 34 r 8 trigger (FILL `surface`, STROKE `sf-border`, 2-px inset,
     inner r 5 FILL = the picked colour, x 471..505) followed by four
     22 x 22 r 6 preset swatches STROKE `sf-border` at
     x 513..535 `#0A6CD6`, 543..565 `#E65C22`, 573..595 `#2BB84D`,
     603..625 `#7C5CFF`. Hint: `picked(): #0A6CD6`.
  3. Label `Meeting time (` + chip `value()` + `)`; **date field**
     y 2211 .. 2246, TEXT `Mon, Sep 7, 2026 · 09:41` (tabular figures)
     with a 16 x 14 calendar pictogram on the right (1.5-px `text-dim`
     rounded outline, two 2 x 5 tabs on top 7 px apart, one 1.5-px
     horizontal rule 3 px below the top edge).
     Hint: `value(): 2026-09-07T09:41`.

#### Card 13 — Image / SVGView (col 3)
* Title: `Image` + ` · ` + `SVGView` + ` (flat subset)`
* Subtitle: `image.sr — textured quad vs flat paths/shapes, no filters or animation.` (2 lines)
* Stack, 10 px apart:
  1. **ImageView** y 2005 .. 2115, full content width (x 857..1194),
     STROKE `sf-border`, r = theme radius. Its fill is a vertical two-part
     banner: a top band from y 2006 to y 2065.4 (55 % of the interior)
     graduating `accent-hi` -> `accent`, then a solid `surface-2` band to
     the bottom. Caption TEXT `wallpaper.png — textured quad` 12 px colour
     `accent-ink` anchored bottom-left with 8/10 padding — it therefore
     sits on the `surface-2` band and reads as very low contrast. That is
     what the reference shows; keep it.
  2. **SVGView** y 2125 .. 2235, **272 wide** (x 857 .. 1129), left-aligned,
     **r 0**, STROKE `sf-border`, FILL `surface-2`. Three flat shapes
     drawn at scale 1.35 from a 200 x 80 design space with no offset:
     * rounded square: x 871.5, y 2144.9, 70.2 x 70.2, r 13.5, FILL #0A6CD6
     * circle: centre (999.75, 2180), r 35.1, FILL #2BB84D
     * triangle: (1060.5, 2209.7) (1094.25, 2150.3) (1128, 2209.7), FILL #F0B429

     These three fills are **literal sample colours**, unchanged in dark.
* Blank tail.

### Row 6 (y 2298 .. 2476) — one card in column 1, columns 2 and 3 empty

#### Card 14 — Popup / Tooltip (col 1)
* Title: `Popup` + ` modal + toast · ` + `Tooltip`
* Subtitle: `popup.sr — ` + chip `showModal / showToast / dismiss` + `, centered, rounded.` (2 lines)
* Row (gap 8): primary button `Show modal`, default button `Show toast`.
* Hint: `Hover for tooltip: password field (attach(target)).` — the words
  `password field` carry a 1-px **dotted** `text-dim` underline and act as
  the tooltip trigger.
* The modal, the toast and the tooltip bubble are all **hidden** in the
  reference render; their specs are in section 6.

---

## 5. Component inventory -> `gui.qs` class map

`OK` = the SPEC S6 class covers it. `PARTIAL` = the class exists but
cannot express what the reference shows. `NONE` = no S6 class at all.

| # | Visual element | S6 class | Status |
|---|---|---|---|
| 1 | Desktop backdrop | — (window/app background) | OK |
| 2 | Menu bar strip with logo dot + wordmark | `DropDownMenu` | PARTIAL — no logo/brand slot |
| 3 | `File`/`Edit`/`View`/`Window` menus + drop panels | `DropDownMenu` | PARTIAL — no accelerator column, no separators |
| 4 | Menu-bar status cluster (`Wi-Fi`, `100%`, `09:41`) | — | NONE |
| 5 | Battery pictogram | — | NONE |
| 6 | Window frame + shadow | `Window` | PARTIAL — no shadow primitive |
| 7 | Title bar, traffic lights, centred title, min/max/close | `TitleBar` (+ `TITLE_ALIGN_*`) | OK |
| 8 | Title-bar app icon (rounded square + letter) | `TitleBar.setIcon` | PARTIAL — takes a path, not a letter/tint |
| 9 | Segmented switchers (View / Theme / Radius / Title) | — (nearest: `TabControl`) | NONE as a control |
| 10 | Toolbar group labels | `Label` | PARTIAL — fixed 14 px, no `text-dim` role |
| 11 | View-pane strip + swapping panes | `View` + `Window.showView` | OK |
| 12 | Card container | `Box` | OK |
| 13 | Card title (mixed weight runs) | `Label` | PARTIAL — one weight, one size per Label |
| 14 | Card subtitle / hint (wrapping, dim) | `Label` | PARTIAL — no wrapping, no size/colour control |
| 15 | Inline `code` chip inside a sentence | — | NONE |
| 16 | Colour sample swatch (30x22 r6) | `Box` | OK |
| 17 | Type specimen 19 px / bold / italic | `Label` + `Font` | PARTIAL — no control accepts a `Font` |
| 18 | Buttons: default / primary / danger / disabled | `Button` | OK (`src/button.sr` adds `setKind`; S6 does not list it) |
| 19 | Icon-only copy button + field | `ClipboardCopyControl` | OK (`src/clipboard.sr` draws the sheet glyph) |
| 20 | Box demo | `Box` | OK |
| 21 | Plain label / link label | `Label` | OK |
| 22 | Canvas with grid + circle + rounded rect | `Canvas` (`onDraw`) | OK |
| 23 | HorizontalLine | `HorizontalLine` | OK |
| 24 | Text / password / email / numeric fields | `TextBox` | OK |
| 25 | Invalid-field outline | `TextBox` | PARTIAL — no `setInvalid`; `src/textinput.sr` has `isInvalidVisual()` |
| 26 | Text area | `TextArea` | OK |
| 27 | Checkbox + tick | `CheckBox` | OK |
| 28 | Radio group | `RadioButton` | OK |
| 29 | Toggle pill | `ToggleSwitch` | OK |
| 30 | Slider 1-value | `Slider` | OK |
| 31 | Slider 2-value | `Slider` (`setDual`) | OK |
| 32 | Progress bar | `ProgressBar` | OK |
| 33 | Indeterminate progress in `ok` green | `ProgressBar` | PARTIAL — S6 has no indeterminate flag (`src/slider.sr` does) |
| 34 | ListView + selected row | `ListView` | OK |
| 35 | Check list | `CheckListView` | OK |
| 36 | Tree with disc/ring markers + selected pill | `TreeView` | PARTIAL — no marker glyphs in the spec |
| 37 | Record table + selected row | `Table` | OK |
| 38 | Spreadsheet sheet (letters, numbers, cell grid, single-cell selection) | `Table` | PARTIAL — `src/list.sr` has `sheetColumnLetter/sheetRowLabel/selectedColumn`; S6 does not |
| 39 | Name box + `fx` + formula value | — | NONE |
| 40 | Tab strip | `TabControl` | OK |
| 41 | Tab page host | `TabView` | OK |
| 42 | Dropdown field + chevron | `DropDownSelector` | OK |
| 43 | Dropdown option list with `✓` marker | `DropDownSelector` | OK |
| 44 | Colour trigger swatch | `ColorPicker` | OK |
| 45 | Four colour preset swatches | — | NONE (four `Box`es + click handlers) |
| 46 | Colour popup: SV square + hue slider + hex + Done | `ColorPicker` | PARTIAL — needs 2-D and rainbow gradients |
| 47 | Date field + calendar pictogram | `DateTimePicker` | OK |
| 48 | Calendar popup (month grid, dim days, today ring, time steppers) | `DateTimePicker` | OK (`src/picker.sr`) |
| 49 | ImageView banner + caption | `Image` | PARTIAL — gradient approximated by solid bands |
| 50 | SVGView flat shapes | `SVGView` | OK |
| 51 | Popup modal | `Popup` | OK |
| 52 | Toast | `Popup.showToast` | OK |
| 53 | Tooltip bubble | `Tooltip` | OK |
| 54 | Dotted-underline tooltip trigger | `Label` | PARTIAL — no dotted underline style |
| 55 | Footer strip | `Box` + `Label` | PARTIAL — same rich-text problem as #14/#15 |
| 56 | Drop shadows under floating surfaces | — | NONE |
| 57 | Focus rings | metrics exist (`FOCUS_WIDTH`) | OK |

---

## 6. Hidden / on-demand surfaces

These are part of the design but are **not visible** in either PNG. Specs
come from the stylesheet; no pixel verification was possible.

### 6.1 Drop-down menu panel
Opens 6 px below its menu button, left-aligned to it. Min width 210,
FILL `surface`, STROKE `sf-border`, r = theme radius, padding 5, SHADOW.
Items: 13 px, padding 6/10, r 7, label left and accelerator right
(12 px at 65 % opacity), hover FILL `accent` with `accent-ink` text.
Separator: 1-px `sf-border` line, 5 px above/below, inset 8 px each side.

### 6.2 Dropdown option list
Opens 6 px below the field, matching its width. FILL `surface`, STROKE
`sf-border`, r = theme radius, padding 5, SHADOW. Rows 13.5 px, padding
7/10, r 7, hover FILL `surface-2`; the selected row is weight 600 and
carries a trailing `✓` in `accent`.

### 6.3 Calendar popup (DateTimePicker)
264 wide, opens 6 px below the field. FILL `surface`, STROKE `sf-border`,
r = theme radius, padding 10 top / 12 sides / 12 bottom, SHADOW.
* Head row: 27 x 27 r 8 nav buttons `‹` and `›` (FILL `surface-2`,
  STROKE `sf-border`, 15 px) around a centred 13 px weight 600 month
  title, e.g. `September 2026`; 6 px below it the day-of-week row
  `Mo Tu We Th Fr Sa Su` at 10.5 px `text-dim`.
* Day grid: 7 columns, 2-px gaps, square cells, 12.5 px, r 8. Adjacent-month
  days use `text-dim` at 45 % opacity; today carries a 1.5-px inset
  `accent` ring; the selected day is FILL `accent` + `accent-ink` weight 700.
  The grid is Monday-first and stops at the end of the week that closes
  the month.
* Time row: 1-px `sf-border` rule on top, 8 px padding. Two steppers
  (26 x 18 r 6 `+` / `−` buttons above and below a 13 px weight 700
  tabular value, min width 26) reading `09` and `41`, separated by a bold
  `text-dim` `:`; a primary `Done` button (12.5 px, padding 5/14) pushed
  to the right.

### 6.4 Colour popup (ColorPicker)
236 wide, opens 6 px below the trigger. FILL `surface`, STROKE
`sf-border`, r = theme radius, padding 12, SHADOW.
* Saturation/value square: 1:1, r 8, base = the pure hue, overlaid by a
  white->transparent horizontal ramp and a transparent->black vertical
  ramp; a 16-dia. cursor with a 2.5-px white ring at (S %, 100−V %).
* Hue slider: 14 tall, r pill, a six-stop rainbow ramp
  (#FF0000, #FFFF00, #00FF00, #00FFFF, #0000FF, #FF00FF, #FF0000);
  18-dia. white thumb STROKE `sf-border`.
* Footer row (10 px above): 26 x 26 r 7 preview square STROKE `sf-border`,
  the hex `code` chip (`#0A6CD6`), and a primary `Done` button on the right.

### 6.5 Modal, toast, tooltip
* **Modal** — FILL `surface`, STROKE `sf-border`, r 12, padding 16/18,
  SHADOW, 8 px below the trigger row. Title `Update available` 14 px
  weight 700; body `Silver 0.2.0 is ready — modal popup blocks the view
  until dismissed.` 13 px `text-dim`; then a button row (gap 8) with a
  primary `Install` and a default `Later`.
* **Toast** — FILL `surface-2`, STROKE `sf-border`, r pill, padding 8/18,
  13 px `text`, centred, 8 px below the row. Text
  `Saved — toast auto-dismisses after a few seconds.` Auto-dismiss 2600 ms.
* **Tooltip bubble** — appears 8 px above the trigger, horizontally
  centred on it. FILL `text` (the *foreground* colour), TEXT colour `bg`,
  12 px, padding 6/10, r 8, single line, no shadow. Text
  `Must be 8+ characters`.

---

## 7. Text inventory

Every literal string in the reference, grouped by owner. `·` is U+00B7,
`—` is U+2014, `–` is U+2013, `…` is U+2026, `×` is U+00D7,
`‹ ›` are U+2039/U+203A, `−` is U+2212, `✓` is U+2713.

**Menu bar** — `Silver` · `File` · `Edit` · `View` · `Window` ·
`Wi-Fi` · `100%` · `09:41`
**File menu** — `New Window`/`Ctrl+N`, `Open…`/`Ctrl+O`, (separator),
`Close Window`/`Ctrl+W`
**Edit menu** — `Cut`/`Ctrl+X`, `Copy`/`Ctrl+C`, `Paste`/`Ctrl+V`
**View menu** — `Dark / Light`/`S6`, `Next Tab`/`Ctrl+Tab`
**Window menu** — `Home`/`1`, `Settings`/`2`, `About`/`3`

**Title bar** — `S` · `Silver App — controls gallery` · `–` · `+` · `×`
(button tooltips: `Minimize`, `Maximize`, `Close`)

**Toolbar** — `View`: `Home` `Settings` `About` · `Theme`: `Light` `Dark` ·
`Radius`: `0` `4` `8` `10` `16` · `Title`: `Left` `Center` `Right`

**View panes**
* Home (active) — `Home ` `View(0, 0, 800, 600)` ` — ` `win.showView(home)`;
  body: `Control base (` `control.sr` `): x/y/width/height, visible, enabled, parent/children. ` `App.run()` ` pumps frames; ` `detectSystemTheme()` ` runs once at start, then everything is data-driven.`
* Settings — `Settings — state belongs to the view, switching back restores it`;
  body: `Views never own surfaces. Pick a theme or radius above, flip to Home, flip back: the panes keep their state.`
* About — `About — one bundle ` `build/gui.qs` `, module ` `gui`;
  body: `Consumers write ` `import * from gui;` ` All pixels are vulkan.qs draws; no OS-native button, edit, list or dialog is ever instantiated.`

**Card 1 Color** — `Color` `rgb()` `rgba()` ·
`color.sr — borders are a lighter shade of their own fill (S5).` ·
`background` `#EFF1F4` · `foreground` `#202027` · `accent` `#0A6CD6` ·
`surface` `#FFFFFF` · `border` `#3C3C44` `on dark` · `textDim` `#6F6F78` ·
`Draw sites read ` `currentTheme()` ` — never hardcoded RGB literals.`

**Card 2 Font** — `Font` `("SF Pro", 13)` ·
`font.sr — bold / italic flags, sized typeface runs.` ·
`Agile fox 0123456789` · `Bold semibold title` ` · ` `italic emphasis` ·
`12px secondary / caption — ` `setBold()` ` · ` `setItalic()`

**Card 3 Theme** — `Theme` ` Dark / Light` ·
`theme.sr — ` `themeDark()` ` · ` `themeLight()` ` · ` `setTheme()` `.` ·
`Light` · `Dark` ·
`Same pixels everywhere: metrics come from theme data, no per-frame OS queries.`

**Card 4 Box/Label/Canvas** — `Box` `Label` `Canvas` ·
`box.sr · label.sr · canvas.sr — plain label vs link label.` ·
`Box — generic rounded container for grouping controls.` ·
`Plain label text` · `Link label (onLinkOpen)` ·
`Canvas ` `onDraw` ` handler re-issues vulkan.qs draws. ` `HorizontalLine` ` below is a sharp 1-px element:`

**Card 5 Button/Clipboard** — `Button` `ClipboardCopyControl` ·
`button.sr · clipboard.sr — ` `onClick` ` / one-shot ` `copy()` ` + ` `onCopy` `.` ·
`Click Me` · `Cancel` · `Delete` · `Disabled` ·
`Clipboard: one-shot copy, no monitoring.` · `hello silver 🦊` ·
`Copy` (button label/tooltip) ·
`Press Copy — reads ` `text()` ` inside the handler.` ·
after copy: `Copied — onCopy fired.` / on failure:
`Copy blocked — select the text manually.`

**Card 6 TextBox/TextArea** — `TextBox` ` kinds · ` `TextArea` ·
`textinput.sr — kind is a whole-string check: text / password / email / numeric.` ·
`text` `Silver App` · `password (masked via atlas glyphs)` `s3cret` ·
`email (validated on submit)` `not-an-email` ·
`numeric (digits filtered)` `42` ·
`TextArea (onChange)` `Multi-line notes…`

**Card 7 Selection** — `CheckBox` `RadioButton` `ToggleSwitch` ·
`toggle.sr — custom div builds (no native inputs); handlers read ` `checked()` ` / ` `selected()` ` / ` `on()` `.` ·
`Enable notifications ` `onChange` · `Launch at login` ·
`checked(): notifications=true, login=false` ·
`Light` `Dark` `System` · `selected(): Light` ·
`Wi-Fi ` `onToggle` · `Bluetooth` · `on(): wifi=true, bluetooth=false`

**Card 8 Slider/ProgressBar** — `Slider` ` 1-value / 2-value · ` `ProgressBar` ·
`slider.sr — custom div builds (no native range inputs): ` `min()/max()/value()` ` + ` `value2()/dual()` `. Drag, click, or focus + arrows.` ·
`Volume — ` `65` · `Range (dual) — ` `20 – 80` ·
`Download 65 / 100` · `Working…`

**Card 9 Lists** — `ListView` `CheckListView` `TreeView` ·
`list.sr — ` `onSelect` ` / ` `onChange` `; paths like ` `src/gui.sr` `.` ·
`Finder` `Terminal` `TextEdit` `Music` ·
`rust-toolchain` `vulkan-sdk` `molten-vk (later)` ·
`src` `gui.sr` `theme.sr` `button.sr` `build` `gui.qs`

**Card 10 Table/sheet** — `Table` `setColumns / addRow / cellAt` ` · spreadsheet sheet` ·
`list.sr — record table beside a spreadsheet-style sheet: lettered columns, numbered rows, full cell lines, name box + formula bar.` ·
`Name` `Size` `Kind` ·
`gui.sr` `4 KB` `facade` · `theme.sr` `9 KB` `look data` · `button.sr` `6 KB` `widget` ·
`B2` `fx` `9 KB` · `A` `B` `C` `D` · `1` `2` `3` `4` `5` ·
`gui.sr` `4 KB` `facade` `src` · `theme.sr` `9 KB` `look data` `src` ·
`button.sr` `6 KB` `widget` `src` · `slider.sr` `7 KB` `widget` `src` ·
`canvas.sr` `3 KB` `view` `src`

**Card 11 Tabs** — `TabControl` ` + ` `TabView` ·
`tab.sr — page host driven by the tab strip (` `onTabChange` `).` ·
`General` `Display` `Sound` ·
`General page — language, appearance, sidebar size.` ·
`Display page — brightness slider lives in ` `Sliders` `.` ·
`Sound page — output volume + alert tone.`

**Card 12 Pickers** — `DropDownSelector` `ColorPicker` `DateTimePicker` ·
`dropdown_selector.sr · picker.sr — modern custom div select (read-only press-to-pick field, not a menu bar).` ·
`Output device` · `Built-in Speakers` `Headphones` `HDMI Monitor` ·
`selected(): Built-in Speakers` ·
`Accent color (` `picked()` `)` · `picked(): #0A6CD6` ·
preset labels `Preset blue` `Preset orange` `Preset green` `Preset purple` ·
`Choose color` (dialog label) · `Hue` · `Done` · `#0A6CD6` ·
`Meeting time (` `value()` `)` · `Mon, Sep 7, 2026 · 09:41` ·
`value(): 2026-09-07T09:41` ·
`Choose date and time` · `September 2026` · `‹` `›` ·
`Mo` `Tu` `We` `Th` `Fr` `Sa` `Su` · `09` `:` `41` · `+` `−` · `Done` ·
month names `January`…`December`, short months `Jan`…`Dec`,
weekday shorts `Sun`…`Sat`

**Card 13 Media** — `Image` ` · ` `SVGView` ` (flat subset)` ·
`image.sr — textured quad vs flat paths/shapes, no filters or animation.` ·
`wallpaper.png — textured quad` · `SVGView flat shapes` (accessible name)

**Card 14 Dialogs** — `Popup` ` modal + toast · ` `Tooltip` ·
`popup.sr — ` `showModal / showToast / dismiss` `, centered, rounded.` ·
`Show modal` · `Show toast` ·
`Update available` · `Silver 0.2.0 is ready — modal popup blocks the view until dismissed.` · `Install` · `Later` ·
`Saved — toast auto-dismisses after a few seconds.` ·
`Hover for tooltip: ` `password field` ` (attach(target)).` ·
`Must be 8+ characters`

**Footer** — `Opaque-mac notes.` (weight 700, colour `text`) then, in
`text-dim`:
`Shapes follow macOS 26 Tahoe (rounded cards, traffic lights, pill switches, SF stack); fills stay fully opaque like Ubuntu Yaru — no blur, no translucency, so the same pixels ship on every OS. Radius ` `0/4/8/10/16` ` mirrors ` `setDefaultCornerRadius()` ` (default 8); title ` `Left/Center/Right` ` mirrors ` `TITLE_ALIGN_*` `; theme ` `Light/Dark` ` mirrors ` `setTheme()` `. There is no macOS 27 yet — this projects the Tahoe direction forward without its glass.`
(3 lines at the 1180-px width; the middle line is ~20 px tall because of
the chips.)

---

## 8. Gaps — things the current control set cannot express

Ordered by how much they block a 1:1 rebuild. This is the list the
implementer should read first.

1. **Inline rich-text runs (`code` chips).** Roughly 60 of the strings in
   this gallery are sentences with a differently-styled sub-run: a mono
   12 px chip on `code-bg` with a `bg-border` outline, r 6, padding 1/6,
   18 px tall, sitting inline in a `text-dim` paragraph. `Label` holds
   one string at one size in one colour. SPEC S6 lists "rich-text runs" as
   a *later* milestone. Without it, every card subtitle, hint, view-pane
   body and the footer are unbuildable as shown.
2. **Text metrics on a Label.** `Label.textSize()` is hard-wired to
   `FONT_SIZE` (14). The gallery needs 10.5, 11, 11.5, 12, 12.5, 13,
   13.5, 14 and 19 px, in `text` or `text-dim`, at weights 400/600/700
   and in italic. `Font` exists but **no control accepts one** — there
   is no `setFont`, no `setTextSize`, no `setTextColor` anywhere in
   `src/*.sr`. This is the single largest blocker.
3. **Word wrapping.** Card subtitles, hints, the Box demo, the footer and
   the tab page all wrap to 2-3 lines at their measured widths. `Label`
   is a single 200x20 run with no wrapping and no multi-line height.
4. **No monospace family.** `font.sr` defines only
   `FONT_FAMILY = "System"`. The chips, the sheet name box, the `fx`
   marker and the formula value all need a mono face; `fx` additionally
   needs italic.
5. **No gradient emitter.** `src/image.sr` says so explicitly. Three
   things need one: the ImageView banner (`accent-hi` -> `accent` over
   the top 55 %), the ColorPicker saturation/value square (two crossed
   ramps), and the hue slider (six-stop rainbow). The ImageView is
   currently approximated with two solid blocks — acceptable but visibly
   different from the reference.
6. **No drop shadow.** Seven surfaces carry `dy 12, blur 32` (menu bar,
   window, footer, menu panel, dropdown list, calendar popup, colour
   popup, modal) and four carry small thumb shadows. Nothing in
   `src/*.sr` emits a shadow.
7. **No segmented control.** The four toolbar switchers (View, Theme,
   Radius, Title) are the most prominent chrome in the render and have no
   S6 class. `TabControl` draws the identical shape (trough + active
   pill) but is semantically a page switcher and has no "pressed" concept
   separate from "active page". Either add a `SegmentedControl` or accept
   `TabControl` reuse and document it.
8. **Menu bar is only half a `DropDownMenu`.** Missing: the brand slot
   (accent dot + `Silver` wordmark), the right-hand status cluster
   (`Wi-Fi`, `100%`, battery, `09:41`), per-item **accelerator text**
   (`Ctrl+N` right-aligned in the row) and **separator** rows.
   `addMenuItem(string menu, string item)` has nowhere to put a shortcut.
9. **Spreadsheet sheet.** `src/list.sr` already has
   `sheetColumnLetter()`, `sheetRowLabel()`, `sheetRowHeaderWidth()`,
   `selectedColumn()` and `setFocusedCell()`, so single-cell selection
   and A/B/C/D + 1..5 headers are reachable — but **S6 does not expose
   any of it** (S6's `Table` is `setColumns/addRow/cellAt/onSelect` with
   row selection only). And nothing covers the **name box + `fx` +
   formula value bar** above the grid; that is a separate composite with
   no class.
10. **Battery pictogram** and the whole status cluster have no class.
11. **Colour preset swatch row.** `ColorPicker` is one control with
    `picked()/setPicked()/onPick()`. The reference shows a trigger *plus
    four independent 22 x 22 preset buttons*. Buildable as four `Box`es
    only if `Box` gets a click event — it currently has none.
12. **Tree markers.** The reference draws a filled disc at depth 1 and a
    hollow ring at depth 2 in the indent gutter. `TreeView` has
    `addNode(path)` and an `indentPx()` metric but no marker concept.
13. **`TextBox` invalid state is not in S6.** `src/textinput.sr` exposes
    `isInvalidVisual()/refreshValidity()`, but S6 gives no way to force
    the `danger` outline the email field shows.
14. **`ProgressBar` indeterminate is not in S6.** `src/slider.sr` has
    `setIndeterminate()`; S6 lists only `value/setValue/maximum/setMaximum`.
    The reference draws indeterminate as a 40 %-wide **`ok`-green** fill.
15. **Underline styles.** The link Label needs a solid 1-px underline
    (probably fine — `label.sr` has `underlineOffset()`), but the tooltip
    trigger needs a **dotted** 1-px `text-dim` underline. No dotted line
    primitive exists.
16. **Title-bar app icon.** `TitleBar.setIcon(path)` takes a file path;
    the reference draws an 18 x 18 r 5 `accent` square with a white
    letter `S`. `src/titlebar.sr` has `iconInitial()`, so the
    implementation is ahead of S6 here.
17. **Emoji.** The clipboard field contains `hello silver 🦊`. A colour
    emoji glyph is outside the current atlas story; substituting a
    monochrome glyph or dropping it is a visible deviation — decide
    deliberately.
18. **Grid layout with row stretching.** Cards in a row are stretched to
    the tallest card in that row, and the wide Table card spans the full
    3-column width. `Control` has absolute x/y/w/h only; whichever code
    lays the gallery out must compute the row heights itself (they are
    given in section 3 so this can be hard-coded).
19. **Scroll containers.** The ListView panel is capped at 150 px with
    overflow scrolling. `src/list.sr` has `scrollTop()/visibleRows()`, but
    S6 lists neither, and no scrollbar is drawn in the reference (the
    content fits), so the *visual* is unaffected — flagged only so the
    builder does not invent one.
20. **`code-bg` and the shadow parameters are missing from `theme.sr`.**
    Everything else in section 1 is already there. `code-bg` can alias
    `surface2()` in both themes; the shadow needs three new numbers.
21. **`radius-pill` is missing from the metric constants.**
    `CORNER_RADIUS`, `RADIUS_WINDOW` and `RADIUS_CARD` exist;
    the pill radius (toggle, slider track, progress bar, toast, hue
    slider) does not.
