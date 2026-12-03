# Sources Video

Sources for the Asset Store video, `../Video 3840x2160.mp4`: 16:9, 36 s, music and sound effects, no voiceover. Edit the sources and re-render; never edit the MP4.

```sh
python sound.py          # writes soundtrack.wav
node render.mjs          # renders every frame in headless Chrome at 3840x2160, encodes, muxes the soundtrack
RENDER_SECONDS=3 node render.mjs test.mp4   # quick test of the start
```

Set `CHROME` if Chrome is not at its default install path. ffmpeg must be on the PATH.

## Files

- `animatic.html`: the whole video as one paused GSAP timeline, and the preview: open it in Chrome and press Play (or Space) to watch it with `soundtrack.wav` in sync, or jump to a section with its button. `?t=seconds` opens it paused at a time, silent, which is how `render.mjs` steps it. The look is the screenshots' (cream paper, the three inks, code cards, the value in ink).
- `sound.py`: the soundtrack, synthesized with numpy from a fixed seed. Its comments list each cue and its time.
- `render.mjs`: drives Chrome over the DevTools protocol (no packages needed, Node 18+), pipes PNG frames into ffmpeg.

## Story

One drawn stretch of two gravity zones, Flip (`× -1`) and Heavy (`= 2`), crossed twice: once without Concordance, the value made visible beside it, and once with it, landing on the flag with a bounce. With Concordance, the window first catches the conflict (what no wrapper type does), then one line per write fixes it. The character carries an arrow along its gravity, turned up when it is negative and twice as long at 2, so the value reads on the character too.

| Time | Section | On screen | Caption |
| --- | --- | --- | --- |
| 0 | Without Concordance | Title card, the words alone, 1.5 s | |
| 1.5 | Plain run | The level beside `body.gravityScale`: each zone's line lands as the character crosses its edge and replaces the value. Leaving Heavy writes 1 while Flip still applies: Flip flashes, the value shakes, and the character ends upside down past the flag | Two gravity zones. Each undoes its own change. / Leaving one zone wiped out the other. |
| 10 | With Concordance | Title card, 1.5 s: the words alone, like "Without Concordance" | |
| 12 | Conflict | The Concordance window flags the two scripts overwriting each other, each with its line | See which scripts overwrite each other. |
| 16 | One line | `FlipZone.cs` and `HeavyZone.cs`, two lines each: `(Modifier)` slides into each entry line, each exit's undo is struck out and becomes `Modifier.Stop` | No wrapper type. Keep your line, make it a Modifier. |
| 22 | Concordance run | The same stretch: the Modifiers stack between "before any change" and the value, and leave one by one; the character lands on the flag | Now Modifiers stack on the value. / Each zone removes only its own. |
| 30 | End | The three rings come together, then the name and the tagline | |

## Rules

- One idea: scripts overwrite each other on a value you can't see; Concordance makes the changes combine, and shows them. The other features belong to the gallery.
- Never frame it as "several scripts can share a value": any project can, with a wrapper type and boilerplate. The value is one Unity owns (`Rigidbody2D.gravityScale`), which no wrapper can cover, and the code is the user's own line, kept.
- The level is drawn, not filmed: a schematic reads at a glance and owes nothing to the demo's code. It takes the demo's look (zones in their inks, a disc, a flag) and numbers (1, -1, 2).
- The value is drawn as on screenshot 07: what it was before any change, each change in its zone's ink, the value in ink. Multiply is blue, set is crimson, as in the demo.
- The two code cards hold an entry and an exit line each, so the change reads in one glance, and nothing else: no phase attribute, even where a real project would set one.
- Captions sit on one line, hold at least 0.3 s per word plus 1 s, and use the store text's words (change, before any change), and `Modifier` once the code cards have shown it.
- Every section starts on a bar of the music (120 BPM, a bar every 2 s), every zone entry and exit on a beat or a half-beat.

## Music

The gravity scale has a sound: 1 is G, home; -1 is the D below; 2 is B. The zones' notes are a felt piano, one note per zone edge while the character runs, on the beat it crosses the edge: the note of the value that edge sets. The style is acoustic and swung (felt piano, nylon guitar, upright bass, a small funk kit, a choir on the Concordance moments), in G major at 120 BPM, so it sounds like no other Juste Tools video.

- **Without Concordance**, the card has only the upright bass walking up (B, D) and a rising brush, so the run's first strum is the first chord heard. Each note is damped by the next, over a sparse E minor: upright bass, rimshots, a shaker, one guitar strum a bar. At the first wrong value (leaving Heavy writes 1) the harmony slips to A flat: the wrong G sounds odd over it and the last wrong D sours against it (a tritone from A flat, a semitone from E flat), left ringing alone after the band stops.
- **With Concordance** starts the groove on its card, with a three part choir on G, and keeps it under the window and the code cards: kick, backbeat snare with ghost notes, swung hats, tambourine, upright bass, guitar strums. Four bar variations change the kick, the bass line, the hats and the strums, and every fourth bar ends on a snare fill, so the groove never loops. It keeps its full strength from the card to the end card.
- **The Concordance run** has to sound better than the plain one: the right values, legato and wetter, each piano note doubled by one choir part that moves with the melody (one voice at a time, never a stack of held voices); leaving the last zone lands home on G, with a second choir part on the D under it. Touching the flag rings a quick rising bell chime up the G chord (D, G, B, D), the end card's bell, as the sound of it working. A chord a bar, changing on the bar line (G, E minor, C, G), the groove running on into the end card; the guitar on its downbeats only, so the melody stays clear.
- **End card**: a bell per ring (G, B, D), then a kick, a low G in the bass and the piano, a three part choir on G and a last high bell, ringing out. No guitar.

The zones' piano and the guitar keep few, gently falling harmonics, so the melody never buzzes; the drums keep their crack and sizzle, which carry the energy. The master cuts some mud around 250 Hz and lifts presence around 2 kHz; the reverb is a send, and a light lookahead limiter sets the true peak at -1 dBFS with no saturation. It sits at about -13.1 LUFS.

## Captures

`captures/window-conflict.png`, taken as `_DevTools/Captures/README.md` describes: the Concordance window on a Rigidbody2D's `gravityScale` in Play at 200%, written with plain writes by `FlipZone` and `HeavyZone` in the plain run's order, cropped to the member's Writes and Values: both scripts' lines, and the conflict naming each one's line. Rings in each script's light ink then the warning's ochre come in one after the other, so the eye follows FlipZone's writes, HeavyZone's, then the conflict.

## Rejected

- A tour of features, each behind its own title card: the gallery already covers the features, and that structure is not built from this package's story.
- A number in the middle that lines of code take turns overwriting, with no level: nothing on screen shows what the wrong value does.
- Demo footage for the level: the drawing reads better, and the video need not match the demo.
- Keeping the demo's own `player.Gravity`: a property of the demo's own, so it reads as something a wrapper type does for free.
- `Physics2D.gravity`: a vector, so the value and the set zone read as (0, -9.81) instead of one number.
- Switching the demo itself to `gravityScale` so the video and the demo match: the video only has to look like the demo.
- A montage of other values (`movement.enabled`, `cam.fieldOfView`, `AudioListener.volume`): it repeats the run's idea without adding one.
- Rings drifting apart on the "Without Concordance" card: it read as broken, not as a statement; the words alone are cleaner.
- D, B minor, D, G under the Concordance run, so the landing D falls in a D bar: it sounded worse than ending the run's bars on G then D.
- The rings coming together on the "With Concordance" card: the logo built twice, there and on the end card; it builds once, at the end.
- The Concordance window after the Concordance run, as a recap: it came after the story was over, and what it does best (finding the conflict) belongs before the fix.
- One bar of the theme before the hook's run, the character waiting: it sounded like the start stuttering, and the melody belongs to the run.
- The drawing of the value growing into the Concordance window: the panel scaling and fading while the window appeared read as a glitch, not a transition.
- The hook played backwards and five times faster under the "Without Concordance" card, and a detuned double note for the wrong value: painful to hear.
- A hook before "Without Concordance" with the same run and no value shown: it told the same thing twice.
- The Concordance window before "With Concordance": the window is Concordance, so it belongs to the "with" side.
- The whole Concordance window in the conflict section: at video size its text read too small; the member's details carry the conflict.
- A four-bar theme broken by the zones and played right with Concordance: too long to rewatch, and its opening notes repeated at the start of every run. One note per zone edge says the same in less.
- Softening the whole mix (round stabs, dark quiet drums, top rolled off): it killed the groove. Only the zones' notes needed softening.
- Sound as the core idea, each change a note and the bug a dissonance: it guides the music instead, under a story told by the picture.
- Notes and effects scattered on the events (a drone, one note per zone, knocks): no melody to follow, so nothing is heard going from wrong to right.
- The first score (D major, an electric piano for the zones, a four-on-the-floor groove with saw stabs and pads): too close to the other Juste Tools videos' house grooves, and its mix was dark (almost all of its energy below 500 Hz, everything above 2 kHz about 30 dB down), so it sounded muffled however it was exported. A tanh saturator over the whole mix and pads filtered at 700 to 1300 Hz caused most of it.
- The current score with loud swung hats, tambourine, bright guitar chops, hard pick clicks and 3 dB of added air above 4 kHz: aggressive on the ear. Those sit low now, and the mids carry the clarity instead.
- A harp for the zones' notes and guitar chops on the off sixteenths: built from many slowly falling harmonics, the plucks sounded like an 8-bit tune, and the chops crowded the groove. The zones play a felt piano with a few soft partials; the guitar only strums.
- One groove bar repeated unchanged: it looped audibly. Four variations take turns.
- Softening the drums, the bass and the master along with the melody: muffled again, and the groove lost its energy. Only the melody needed softening.
- Lighter bars under the window: right after the "With Concordance" card hits, the groove seemed to stop.
- Guitar strums under the Concordance run: with the choir holding the zones' notes, a strum every bar plus the upstrokes sounded like a chord spammed over the melody.
- A strum and a low E on the "Without Concordance" card: the same sound came back as the run started, two seconds later.
- A choir holding each zone's note while its Modifier applies, stacking into a chord, then the whole choir on the landing: the held notes built a wall of sound over the melody. One choir part doubles the melody instead.
- A strum and a six part choir on the end card's landing: an extra chord that crowded the rings. Without any choir the end sounded sad; three parts keep it warm.
- The same clean notes in both runs: the plain run, sparser, sounded better than the Concordance run.
- Short, dry notes in the plain run to make it sound worse: ridiculous. The difference comes from the notes and the harmony, never from a cheaper sound.
- The landing G over a C chord bar (G, E minor, C, G under the Concordance run): it never sounded like home.
- Changing the chord inside the landing bar (D, then G on the landing beat): whatever the bass and guitar did around it, the groove after 27 s sounded like a loop restarting. The chords change on the bar line.
- Stopping the groove on the flag, then shifting the Concordance run's bars one beat later: both hid or worsened the loop restart instead of fixing it; the groove runs on as it did.
- Normalizing the soundtrack to -14 LUFS (YouTube's target) when muxing: under the -1 dB peak it compressed the mix by 3.5 dB and the drums sounded muffled. The soundtrack goes in as `sound.py` mixed it.
