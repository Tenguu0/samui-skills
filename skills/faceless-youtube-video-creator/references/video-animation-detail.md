# Video animation — detail

Detail for [video-playbook.md](video-playbook.md). Open when setting `animate`/`entrance`, checking a layout's entrance, or using `--preview`/`--first`.


`"animate": "auto"` in `style.json` (asked in §1b; `--anim auto|off` overrides) films each slide frame by frame in the browser instead of showing a still: the entrance plays over the start of the voice, then the slide holds (scenes keep an idle loop: bob, blink, waving, twinkling stars). The last frame is exactly the still slide, so `--slides` and the sheet still show what the viewer sees.

| Layout | Entrance |
| --- | --- |
| `statement`, `point`, `chapter`, `quote` | the line rises in, the highlight sweeps across (or the `entrance` you pick: word by word, zoom, focus; below) |
| `word` | punches in from large (or the `entrance` you pick) |
| `points` | items slide in one by one; with `reveal`, only the new item (the previous one gets its tick) |
| `number` | `from` fades in, the arrow slides, the value counts up |
| `table`, `fields` | the card rises, rows come in one by one |
| `doc` | lines type in, top to bottom |
| `chat` | bubbles pop in, in order |
| `image` | a gentle zoom settle; the text plate rises |
| `screen`, `mock` | the frame rises in, then the `move`: camera push, spotlight, cursor on an arc, click ripple, the next state fading in (continued cues: only the move) |
| `illustration` | a zoom settle (or the camera move), cut-out layers rise in, then the cast as on a `scene` |
| `doodle` | the drawing draws itself, stroke by stroke, then fills |
| `scene` | the background settles, props and characters pop in, each acts its pose (wave, shrug, hop, jump, droop), extras and bubbles pop |
| `marks` (any) | pins drop, rings open and pulse, paths and arrows draw themselves, tags pop, in order |
| `flow` | boxes pop in in order, each arrow draws itself once both its ends are there, labels fade in, a dot keeps running along every arrow; with `reveal`, only the new box |
| `grid` | cards pop in one by one while the counter counts; at `focusAt` the chosen cards step forward with a ring pulse and the rest blur |
| `versus` | the sides rise in, both demos run at once (balls cross with their easings, bars fill, values count), then the winner lights up |
| `subscribe`, `end` | none (the subscribe click already has its own frames) |

- Entrances take ≤ 1.6 s and never more than 60 % of the slide: a short slide plays them faster.
- **Camera and particles are filmed for the whole slide** (every frame, not an entrance plus a held frame), and the pace's push-in is skipped on those slides (the camera already moves). That costs about 1.5 s of render per second of slide (measured ≈ 45 ms a frame): a 15-minute video with half its slides illustrated adds roughly 10 minutes. Cached like every clip. On layered worlds the aurora sways and the sun glow breathes too.
- A slide that continues the previous one (same layout and title, e.g. `points` stepping `current`, a `doc` moving its `on` lines) only animates what changed.
- `"animate": false` on a cue keeps that slide still.
- **Text entrances** (`"entrance"` in `style.json`, `--entrance` for one run; `scripts/entrance.mjs`): how the headline of a `statement`, `word`, `point`, `chapter` or `quote` slide comes in. `rise` (the default: the entrances above) · `words` (word by word, each popping up after the last; the line under it follows) · `zoom-in` (grows in from small) · `zoom-out` (lands from big) · `focus` (sharpens out of a blur) · `auto` (by layout: a `word` lands from big, a `chapter` grows in, a `quote` sharpens, and statements and points take turns: words, zoom-in, words, focus). The highlight sweeps once the headline has landed, and the lines end exactly where the still has them. `auto` suits pace 5–6, where most slides are short statements; a look can set its own. A cue's `"entrance": "<name>"` sets that slide's (not `auto`), and only on those five layouts.
- `--preview s004,s012` renders just those slides as short MP4s (`$W/video/preview-<id>.mp4`) with estimated timing, to check motion in seconds.
- `--first [30]` renders the video's opening (the slides that start in the first 30 seconds, cut at a slide boundary) with the real voice, look, pace and animations to `$W/out/first-30s.mp4`: the preview the user approves before the full render (SKILL.md §5b). Its voice takes and clips are cached, so the full render reuses them.
- Animated clips are cached in `$W/video/clips/` by content (the slide, its timing, its label and the look: theme, a look's or the video's own CSS, fonts), so a `theme.css` change re-films them; with the brand look's progress bar, a timing change upstream re-films the slides after it.
