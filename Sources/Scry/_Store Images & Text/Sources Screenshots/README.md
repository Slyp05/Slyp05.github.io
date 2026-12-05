# Sources Screenshots

Sources for the twenty-five Asset Store screenshots, 1950x1300. Each page is laid out at 1920x1280 and rendered at scale 1950/1920 to `../Screenshot NN.png` with headless Chrome. Edit the HTML, re-render, never edit a PNG by hand.

```sh
sh render.sh                    # every NN-*.html
sh render.sh 06-controls.html   # one
```

Set `CHROME` if Chrome is not at its default install path. Fonts: Inter from `../Sources Media/fonts/` for text, as on the cover, and Cascadia Code for code (ships with Windows).

## Shared parts

- `frame.css`: the cover's night-violet sky, the headline block, the six layouts below, code cards, captures (`.shot`, two stacked in `.stack`) and their placeholders (`.ph`), callouts, chips, the key cap, and Unity's Windows confirmation and right-click menu (`.win-dialog`, `.win-menu`).
- `highlight.js`: colours the C# inside every `<pre class="cs">`, in the cover's code colours. `«text»` marks the line a slide is about, `‹text›` a read, `⟪text⟫` a write, `~~text~~` code struck out.
- `slide.js`: draws the starfield (`sky()`) and the crystal ball (`orb()`) from `../Sources Media/parts.js`, so the slides and the cover share one drawing. Once the page has loaded it shifts a column so the beam meets the capture marked `data-beam`, and places each callout near the row it names (`data-y`, in the capture's pixels; `data-shot`, which capture of a stack), joined by a line to a dot on the capture's edge level with that row.

## Asset Store rules

From Unity's [What makes a great key image](https://support.unity.com/hc/en-us/articles/210122403-What-makes-a-great-key-image-and-are-there-any-size-restrictions-): screenshots are at least 1200 wide, show how the asset works and what it can do, and are never only screenshots of the Unity Editor. Marketing images carry no Unity logo, sale banner, watermark or default skybox, and are not blurry, stretched or cropped.

## Rules

- One idea per slide. The title is a plain sentence a buyer understands with no other context, since a screenshot may be the first thing they read. A line under it only where the title needs one. No two slides show the same feature.
- The slides complement the store description, never repeat it: the description lists what Scry does, the slides show concrete cases, and details the description leaves out (unit suffixes, the marks for saved and editor-only values, obsolete fields still holding data, multi-object runs, Settings and Preferences).
- The layout varies with what the slide shows, so the gallery never reads as one slide repeated:
  - Script to Inspector (`pair`): a code card, the crystal ball, the Inspector, where one script causes what the slide shows. Copy as Attribute runs the other way, the ball in the same place. Beside two stacked captures the beam stops at the ball (`in-only`).
  - Vision (`vision`): several one-line code cards beamed through one large crystal ball into the rows they become, as on the cover.
  - Annotated capture (`callouts`): one large capture with labelled callouts on both sides, for the Scry panel and a script nobody read; the search and the errors stack two captures of one component, its rows above its panel.
  - Track (`columns` and `track`): wide, short captures one above the other, each with its moment or its name at the left, for what Scry keeps of your project, a click undone beside the confirmation, and live values over time.
  - Side by side (`side-by-side`): named captures with one short line each, joined by a beam where they show one action, for multi-object runs, Settings and Preferences, asset previews and the docs.
- Code on a slide is short, compiles in a MonoBehaviour, and uses only what Scry reads (checked against the Showcase components and `Scry Built-In.scrydecl`). The part the slide is about carries the violet marker.
- Read and write use Scry's preview colours: teal reads, magenta writes. Errors are red callouts, warnings yellow, as Scry marks them (a divisor set to 0 is a warning).
- The script nobody read is never said to be written by an AI alone: the slide shows only what its Inspector tells.
- Titles use the words Unity users already know; Scry's own names (`_Design/Vocabulary.md`) appear only in callouts.
- No logo or name in the corner: the slides sit on the package's own store page.

## Readers

Every reader finds their slides in the first half, and none needs another's vocabulary:

| Reader | Slides |
| --- | --- |
| New to Unity | 01 (everything shown), 03 (why each row looks as it does), 07 (units on numbers), 10 (headers from comments), 12 (what Unity saves), 13 (buttons that undo) |
| Writes attributes, Odin users included | 02 (the attributes dropped), 05 (custom editors and drawers kept), 06 (controls from code), 08 (fields from Unity calls), 21 (an attribute only to share a choice) |
| Debugs in Play mode | 14 (live values), 15 (run preview), 16 (coroutines, async and events), 22 (several objects at once) |
| Lead developer | 04 (a script nobody read), 19 (data checked against its code), 20 (errors before Play and before the build), 24 (settings for the team) |
| Experienced C# developer | 11 (search inside nested values), 16 (parameters, async and events), 17 (nested dictionaries, queues, polymorphic fields), 18 (properties, dictionaries and 2D arrays saved through other fields) |

## Order and slides

The promise first (most buyers see only the first few): everything in the script, no attributes, the panel that explains each row, a script nobody read, and the custom editors Scry keeps. Then controls, units and Unity's calls, layout, search and what Unity saves, then methods, then values Unity cannot draw and the values saved through other fields, the checks and Copy as Attribute, then what a buyer expects to keep working: multi-object editing, asset previews, the settings and the docs.

| # | Source | Layout | Shows | Captures |
| --- | --- | --- | --- | --- |
| 01 | `01-script.html` | pair | Turret.cs, Unity's Inspector (Speed only) against Scry's (everything, live) | `unity-turret`, `scry-turret` |
| 02 | `02-attributes.html` | pair | `[Range]`, `[ShowInInspector]` and `[Button]` struck out; the clamp in OnValidate is enough | `attributes-free` |
| 03 | `03-panel.html` | callouts | Range's panel: declaration, remarks with a link, its range and unit with their lines, "Only matters while Use Range is on" with Turn Use Range on, Style, Visibility | `panel` |
| 04 | `04-any-script.html` | callouts | A script never opened: bounds, a dropdown, a missing tag, buttons that undo, ask or run on | `any-script` |
| 05 | `05-compatibility.html` | track | A custom editor kept with the crystal ball in its header, a `[Range]` drawer, a prefab override | `custom-editor`, `property-drawer`, `prefab-override` |
| 06 | `06-controls.html` | vision | Clamp, switch, WaitForSeconds and CompareTag, as bounds, a dropdown, a unit and "Missing Tag" flagged as no tag | `control-range`, `control-dropdown`, `control-unit`, `control-tag` |
| 07 | `07-units.html` | pair | Mover.cs: a speed, an impulse and a raycast distance, as m/s, N·s and m | `units` |
| 08 | `08-unity-calls.html` | vision | `gameObject.layer`, a raycast mask, SmoothDamp and Animator.Play, as Unity's layer field, its mask field, seconds with a minimum, and a state name flagged | `api-layer`, `api-mask`, `api-smooth`, `api-state` |
| 09 | `09-relevance.html` | pair | Strikethrough while a toggle is off, read-only from OnValidate, Health's panel saying Awake overwrites it | `relevance` |
| 10 | `10-layout.html` | pair | A `#region`, a `///` separator, a hint, and the last field's tooltip open below it | `layout` |
| 11 | `11-search.html` | callouts | The member search finding hidden and nested members; the component's panel with Hidden, Layout and Show | `search`, `search-panel` |
| 12 | `12-saved.html` | pair | The saved bar, a field with none, an underlined static, `android` after a field only Android code reads, `editor` after one only editor code reads | `saved` |
| 13 | `13-methods.html` | track | Reload clicked, then undone with Ctrl+Z; File.WriteAllText asks first | `method-before`, `method-after`, `method-undone`, the confirmation drawn in HTML |
| 14 | `14-live.html` | pair, track | Turret.cs's getters and method beside the same Inspector at 0, 2 and 4 seconds of Play mode | `live-0`, `live-2`, `live-4` |
| 15 | `15-preview.html` | pair | Take Damage hovered: reads teal, writes magenta, values previewed | `preview` |
| 16 | `16-calls.html` | vision | A parameter field, a coroutine running, an async method given its token, an event's listeners, in Play mode | `call-parameters`, `call-coroutine`, `call-async`, `call-event` |
| 17 | `17-values.html` | vision | A dictionary of lists open three levels deep, a queue, an interface field built in place | `value-squads`, `value-queue`, `value-polymorphic` |
| 18 | `18-covering.html` | side by side | A property, a dictionary saved through two lists and a 2D array saved flat, each beside its code: one row with the saved bar, the fields that save it hidden | `covering-property`, `covering-dictionary`, `covering-grid` |
| 19 | `19-data.html` | callouts | A curve with a key outside its evaluated range, a dictionary missing a key the code reads and holding one it never reads, a format string missing an argument | `data` |
| 20 | `20-errors.html` | callouts | Missing component, missing tag, divisor 0, Editor API in a build, a static with Domain Reload off, an obsolete field still set | `errors`, `errors-panel` |
| 21 | `21-copy-as-attribute.html` | pair, reversed | Hidden in the panel, copied as `[Scry.Visibility.Hidden]` | `copy-as-attribute` |
| 22 | `22-multi.html` | callouts | Three turrets selected: mixed values down to one axis, a property and a method result mixed, Heal run on each, a problem naming its object | `multi-run`, `multi-problem` |
| 23 | `23-asset-previews.html` | side by side | Sprite, prefab and AudioClip previews on hover | `peek-sprite`, `peek-prefab`, `peek-audio` |
| 24 | `24-settings.html` | side by side | Project Settings for the team, Preferences for one user | `project-settings`, `preferences` |
| 25 | `25-documentation.html` | side by side | The Inspector reference and Public API pages | `docs-manual`, `docs-api` |

## Captures

`Captures/` holds the Editor and docs captures the slides show, each placed as `<img class="shot" src="Captures/<name>.png">` at a width that fits its layout, its height following the capture.

The Editor captures come from `Assets/Store Captures/`, outside the exported package and compiled in the Editor only: one script per slide, written to match its code card, in `Store Captures.unity` (one group per slide) and `Base.unity` (the three turrets of slide 22); the asset previews come from the Showcase's Peeks. `StoreCaptureScenes.Build()` rebuilds both scenes and the generated `Data` folder, and `BuildDocs()` adds the `Docs` group; every value a capture needs is set there, never by hand. To retake a capture:

1. Set EditorPrefs `CustomEditorUIScale` to 200 and restart the Editor, in the dark skin. Set it back to 100 afterwards.
2. Through `unity command eval`, `StoreCapture.Open("<group>/<object>", x, y, w, h)` opens a floating Inspector of its own, locked on the object, with Transform folded. `ComponentRect`, `RowRect`, `LabelRect`, `RowButton` and `WindowRect("PanelDropdown")` give screen rects in physical pixels; grab them from the desktop, since a Scry panel is a window of its own. `StoreCaptureSettings.Open` does the same for Project Settings and Preferences.
3. In Play mode, set the Play mode tint to white for the capture. Enter Play mode paused, so game time starts at 0; `StoreCaptureClock.RunTo(seconds)` steps it by a fixed 0.05 s and pauses there, for the live values. Slides 04, 14 and 16 are taken in Play mode; a running method's sweep moves, so grab several frames and keep the one matching the slide.
4. A row's quiet Scry button has no size until the pointer is over the row: hover the row before clicking its button. Rebuild the Inspector with `Open` after clicking folds, so no label keeps the focus color.
5. A capture that sets an answer clears it afterwards (`Answers.ClearVisibility` for slide 21's Hidden), so the next session starts from the code's defaults.
6. Slide 24's Project Settings page is scrolled to its Controls heading.
7. A fold opens with a click on its arrow: setting its toggle from code leaves the row closed. Open the folds, rebuild the Inspector with `Open` so no label keeps the focus color, then drag a dictionary's column divider, which a rebuild resets.

Unity draws its native dialogs and menus at the system scale, not the Editor's, so a 2x capture holds them at 1x. The slides draw both in HTML in their Windows style instead (`.win-dialog`, `.win-menu`, at CSS `zoom` matching the capture), the dialog's icon being Unity's own `UnityPlayerIcon.png` (`Captures/dialog-icon.png`); slide 21's capture is taken without its menu. `native.html` holds the same dialog alone, and `sh render.sh native` renders it at 1x to the User Manual's `img/confirmation`. The docs pages render with headless Chrome at 1110 x 1170 and device scale 4/3.

The User Manual's images (`Assets/Scry/Documentation/img/`) come from the same scenes at 100% UI scale, with the `Docs` group that `StoreCaptureScenes.BuildDocs()` adds.
