# Sources Screenshots

Sources for the twenty-nine Asset Store screenshots, 1950x1300. Each page is laid out at 1920x1280 and rendered at scale 1950/1920 to `../Screenshot NN.png` with headless Chrome. Edit the HTML, re-render, never edit a PNG by hand.

```sh
sh render.sh                    # every NN-*.html
sh render.sh 06-controls.html   # one
```

Set `CHROME` if Chrome is not at its default install path. Fonts: Inter from `../Sources Media/fonts/` for text, as on the cover, and Cascadia Code for code (ships with Windows).

## Shared parts

- `frame.css`: the cover's night-violet sky, the headline block, the seven layouts below, code cards, captures (`.shot`, two stacked in `.stack`) and their placeholders (`.ph`), callouts, chips, the key cap, and Unity's Windows confirmation and right-click menu (`.win-dialog`, `.win-menu`).
- `highlight.js`: colours the C# inside every `<pre class="cs">`, in the cover's code colours. `«text»` marks the line a slide is about, `‹text›` a read, `⟪text⟫` a write, `~~text~~` code struck out.
- `slide.js`: draws the starfield (`sky()`) and the crystal ball (`orb()`) from `../Sources Media/parts.js`, so the slides and the cover share one drawing. Once the page has loaded it shifts a column so the beam meets the capture marked `data-beam`, and places each callout near the row it names (`data-y`, in the capture's pixels; `data-shot`, which capture of a stack), joined by a line to a dot on the capture's edge level with that row. An image marked `data-pending="WxH"` is a capture still to take: a box of that size stands for it, with the file's name and its alt text, which says what the capture holds.

## Asset Store rules

From Unity's [What makes a great key image](https://support.unity.com/hc/en-us/articles/210122403-What-makes-a-great-key-image-and-are-there-any-size-restrictions-): screenshots are at least 1200 wide, show how the asset works and what it can do, and are never only screenshots of the Unity Editor. Marketing images carry no Unity logo, sale banner, watermark or default skybox, and are not blurry, stretched or cropped.

## Rules

- One idea per slide. The title is a plain sentence a buyer understands with no other context, since a screenshot may be the first thing they read. A line under it only where the title needs one. No two slides show the same feature.
- The slides complement the store description, never repeat it: the description lists what Scry does, the slides show concrete cases, and details the description leaves out (unit suffixes, the marks for saved and editor-only values, obsolete fields still holding data, multi-object runs, Settings and Preferences).
- The layout varies with what the slide shows, so the gallery never reads as one slide repeated:
  - Script to Inspector (`pair`): a code card, the crystal ball, the Inspector, where one script causes what the slide shows. Copy as Attribute runs the other way, the ball in the same place. Beside two stacked captures the beam stops at the ball (`in-only`).
  - Vision (`vision`): several one-line code cards beamed through one large crystal ball into the rows they become, as on the cover.
  - Annotated capture (`callouts`): one large capture with labelled callouts on both sides, for the Scry panel and a script nobody read; the search and the errors stack two captures of one component, its rows above its panel. What holds for the whole package, no row of the capture, goes in chips along the bottom.
  - Track (`columns` and `track`): wide, short captures one above the other, each with its moment or its name at the left, for what Scry keeps of your project, a click undone beside the confirmation, and live values over time.
  - Side by side (`side-by-side`): named captures with one short line each, for values serialized through other fields, Settings and Preferences, and the docs.
  - Tiles (`tiles`): six small captures in two rows, each with its name and one short line, for the quality of life features no slide of their own would hold.
- Code on a slide is short, compiles in a MonoBehaviour, and uses only what Scry reads (checked against the Showcase components and `Scry Built-In.scrydecl`). The part the slide is about carries the violet marker.
- Read and write use Scry's preview colours: teal reads, magenta writes. Errors are red callouts, warnings yellow, as Scry marks them (a divisor set to 0 is a warning).
- The script nobody read is never said to be written by an AI alone: the slide shows only what its Inspector tells.
- Text reads as one developer would say it to another: a short plain sentence that says what happens, with no clever turn of phrase. Titles use the words Unity users already know; Scry's own names (`_Design/Vocabulary.md`) appear only in callouts.
- No logo or name in the corner: the slides sit on the package's own store page.

## Readers

Every reader finds a slide among the first eight, and none needs another's vocabulary:

| Reader | Slides |
| --- | --- |
| New to Unity | 01 (everything shown), 03 (why each row looks as it does), 04 (buttons that undo), 10 (units on numbers), 12 (headers from comments), 14 (what Unity serializes) |
| Writes attributes, Odin users included | 02 (the attributes dropped), 08 (custom editors and drawers kept), 09 (controls from code), 23 (an attribute only to share a choice) |
| Debugs in Play mode | 04 (methods as buttons), 15 (live values), 16 (run preview), 17 (coroutines, async and events), 24 (several objects at once) |
| Lead developer | 05 (a script nobody read), 21 (data checked against its code), 22 (errors before Play and before the build), 26 (plugins described), 27 (performance), 28 (settings for the team) |
| Experienced C# developer | 06 (nested dictionaries, queues, any collection), 13 (search inside nested values), 18 (interface fields), 19 (arrays of any rank), 20 (properties, dictionaries and 2D arrays serialized through other fields), 25 (a shared interface edited at once) |

## Order and slides

The promise first (most buyers see only the first few): everything in the script, no attributes, the panel that explains each row, methods as buttons, a script nobody read, the values Unity cannot draw, the quality of life features, and the custom editors Scry keeps. Then controls, units, relevance, layout, search and what Unity serializes, then what a method does and how it runs, then types, grids and the values serialized through other fields, the checks and Copy as Attribute, editing several objects, plugins, performance, the settings and the docs.

| # | Source | Layout | Shows | Captures |
| --- | --- | --- | --- | --- |
| 01 | `01-script.html` | pair | Elevator.cs, Unity's Inspector (Floors only) against Scry's (everything, live) | `unity-elevator`, `scry-elevator` |
| 02 | `02-attributes.html` | pair | `[Range]`, `[ShowInInspector]` and `[Button]` struck out from Weathervane.cs; the `Mathf.Repeat` in OnValidate is enough, and gives a heading that loops | `attributes-free` |
| 03 | `03-panel.html` | callouts | Range's panel: declaration, remarks with a link, its range and unit with their lines, "Only matters while Use Range is on" with Turn Use Range on, Style, Visibility | `panel` |
| 04 | `04-methods.html` | track | Brew clicked, then undone with Ctrl+Z; File.WriteAllText asks first, in a confirmation drawn in HTML | `method-before`, `method-after`, `method-undone` |
| 05 | `05-any-script.html` | callouts | A script never opened: bounds, a dropdown, a missing tag, buttons that undo, ask or run on | `any-script` |
| 06 | `06-values.html` | vision | A dictionary of lists keyed by an enum, open three levels deep, a queue, an ObservableCollection with two elements selected | `value-menu`, `value-queue`, `value-specials` |
| 07 | `07-quality-of-life.html` | tiles | An asset preview, Create on an empty ScriptableObject field, recaps (one from a `ToString()`), Reset, a layer picked by name on an int, a referenced object opened beside | `peek-sprite`, `qol-create`, `qol-recaps`, `qol-reset`, `qol-layer`, `qol-reference` |
| 08 | `08-compatibility.html` | track | A custom editor kept with the crystal ball in its header, a `[Range]` drawer, a prefab override | `custom-editor`, `property-drawer`, `prefab-override` |
| 09 | `09-controls.html` | vision | Clamp, a switch over 1, 2 and 4, a raycast mask and Animator.Play, as bounds, a dropdown, Unity's mask field and a state name flagged | `control-range`, `control-dropdown`, `api-mask`, `api-state` |
| 10 | `10-units.html` | pair | Car.cs: km/h behind `/ 3.6f`, rpm, kN and seconds | `units-car` |
| 11 | `11-relevance.html` | pair | Strikethrough while a toggle is off, read-only from OnValidate, Heat's panel saying Awake overwrites it | `relevance` |
| 12 | `12-layout.html` | pair | A `#region`, a `///` separator, a hint, and the last field's tooltip open below it | `layout` |
| 13 | `13-search.html` | callouts | The member search finding hidden and nested members; the component's panel with Hidden, Layout, Type Picker and Show | `search`, `search-panel` |
| 14 | `14-serialized.html` | pair | The serialized bar, a field with none, an underlined static, `android` after a field only Android code reads, `editor` after one only editor code reads | `serialized` |
| 15 | `15-live.html` | pair, track | Flashlight.cs's getters and method beside the same Inspector at 0, 2 and 4 seconds of Play mode | `live-0`, `live-2`, `live-4` |
| 16 | `16-preview.html` | pair | Take Damage hovered: reads teal, writes magenta, values previewed | `preview` |
| 17 | `17-calls.html` | vision | A parameter field, a coroutine running, an async method given its token, an event's listeners, in Play mode | `call-parameters`, `call-coroutine`, `call-async`, `call-event` |
| 18 | `18-type-picker.html` | pair | An interface field's type menu, then the Welder one click made, open | `type-picker-menu`, `type-picker-welder` |
| 19 | `19-grids.html` | callouts | A type chart named by its enum; a 3D array folded into layers, one cell open | `grid-type-chart`, `grid-chunk` |
| 20 | `20-covering.html` | side by side | A property, a dictionary serialized through two lists and a 2D array serialized flat, each beside its code: one row with the serialized bar, the fields behind it hidden | `covering-property`, `covering-dictionary`, `covering-grid` |
| 21 | `21-data.html` | callouts | A curve with a key outside its evaluated range, a dictionary missing a key the code reads and holding one it never reads, a format string missing an argument | `data` |
| 22 | `22-errors.html` | callouts | Missing component, missing tag, divisor 0, Editor API in a build, a static with Domain Reload off, an obsolete field still set | `errors`, `errors-panel` |
| 23 | `23-copy-as-attribute.html` | pair, reversed | Hidden in the panel, copied as `[Scry.Visibility.Hidden]` | `copy-as-attribute` |
| 24 | `24-multi.html` | callouts | Three penguins selected: mixed values down to one axis, a property and a method result mixed, Feed run on each, a problem naming its object | `multi-run`, `multi-problem` |
| 25 | `25-shared.html` | pair | A Skeleton and a Crate selected: Unity's message that they cannot be multi-edited against Scry's section for the interface they share | `shared-unity`, `shared-scry` |
| 26 | `26-plugins.html` | pair | A declaration file for a DLL's method: a misspelt cue flagged, limits and seconds on its other argument | `plugins` |
| 27 | `27-performance.html` | callouts | A list of 99,999 elements open, a live getter, a slow one paused | `performance` |
| 28 | `28-settings.html` | side by side | Project Settings for the team, Preferences for one user, each page without its window's list | `project-settings`, `preferences` |
| 29 | `29-documentation.html` | side by side | The Inspector reference and Public API pages | `docs-manual`, `docs-api` |

## Captures

`Captures/` holds the Editor and docs captures the slides show, each placed as `<img class="shot" src="Captures/<name>.png">` at a width that fits its layout, its height following the capture.

The Editor captures come from `Assets/Store Captures/`, outside the exported package and compiled in the Editor only: one script per slide, written to match its code card, in `Store Captures.unity` (one group per slide, named after its topic, as the scripts' folders are, so a slide inserted renames nothing) and `Base.unity` (the three penguins of slide 24); the asset preview comes from the Showcase's Peeks. Each slide has a subject of its own, and none is a Turret: names, fields, numbers and methods never repeat from one slide to another, so the gallery does not read as one component shown again and again. An example can show a small feature its slide does not name, such as the looping heading of slide 02. `StoreCaptureScenes.Build()` rebuilds both scenes and the generated `Data` folder, and `BuildDocs()` adds the `Docs` group; every value a capture needs is set there, never by hand.

Take captures in a throwaway copy of the project, with this one closed: they restart the Editor at another scale, rebuild the scenes and give answers. Only the images, the scripts and scenes of `Assets/Store Captures/`, and the pages come back. To retake a capture:

1. Set EditorPrefs `CustomEditorUIScale` to 200 and restart the Editor, in the dark skin. Set it back to 100 afterwards.
2. Through `unity command eval`, `StoreCapture.Open("<group>/<object>", x, y, w, h)` opens a floating Inspector of its own, locked on the object, with Transform folded. `ComponentRect`, `RowRect`, `LabelRect`, `RowButton` and `WindowRect("PanelDropdown")` give screen rects in physical pixels; grab them from the desktop, since a Scry panel is a window of its own. `StoreCaptureSettings.Open` does the same for Project Settings and Preferences.
3. In Play mode, set the Play mode tint to white for the capture. Enter Play mode paused, so game time starts at 0; `StoreCaptureClock.RunTo(seconds)` steps it by a fixed 0.05 s and pauses there, for the live values. Slides 05, 15 and 17 are taken in Play mode; a running method's sweep moves, so grab several frames and keep the one matching the slide.
4. A row's quiet Scry button has no size until the pointer is over the row: hover the row before clicking its button. Rebuild the Inspector with `Open` after clicking folds, so no label keeps the focus color.
5. A capture that sets an answer clears it afterwards (`Answers.ClearVisibility` for slide 23's Hidden), so the next session starts from the code's defaults.
6. Slide 28 shows the settings pages alone, cropped without the window's list, Project Settings open on Controls and Value Checks.
7. A fold opens with a click on its arrow: setting its toggle from code leaves the row closed. Open the folds, rebuild the Inspector with `Open` so no label keeps the focus color, then drag a dictionary's column divider, which a rebuild resets.
8. Remove the image's `data-pending` once its capture is in `Captures/`, and move each callout's `data-y` to its row.
9. A size on a slide is written in nines, as 99,999: a sixth digit overflows the size box.

Unity draws its native dialogs and menus at the system scale, not the Editor's, so a 2x capture holds them at 1x. The slides draw both in HTML in their Windows style instead (`.win-dialog`, `.win-menu`, at CSS `zoom` matching the capture), the dialog's icon being Unity's own `UnityPlayerIcon.png` (`Captures/dialog-icon.png`); the captures of slide 23 and of slide 07's Reset are taken without their menu, whose entries are checked against the real one. `native.html` holds the same dialog alone, and `sh render.sh native` renders it at 1x to the User Manual's `img/confirmation`. The docs pages render with headless Chrome at 1110 x 1170 and device scale 4/3.

The User Manual's images (`Assets/Scry/Documentation/img/`, PNG files with no extension) come from the same scenes at 100% UI scale, most of them from the `Docs` group that `StoreCaptureScenes.BuildDocs()` adds. Each image has a subject of its own, and only the page that prints a Turret's code shows a Turret. They are 400 wide, an Inspector's width, except these:

- `doc-comments` and `one-row` put the script, drawn in HTML, left of the Inspector.
- `saved-through` and `serialized-bar` have a strip of the Inspector's background left of the bar, with an arrow pointing at it. `serialized-bar` is enlarged 3 times: at normal size the bar is too thin to see.
- `object-reference` puts the Inspector and the Properties window side by side.
- `declaration-problems`, `project-settings`, `preferences` and `analysis-failed` keep the width of their window, and `hidden-list`, `show-filters` and `style-lock` are cropped from a panel.

At 100% the native menus are captured as they are. A screen grab holds no pointer, so the images whose alt text names it have one drawn in. The code printed on a page (`Controls`, `Headers`, `HeightMap`, `Turret`) matches its script.
