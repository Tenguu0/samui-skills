# Video playbook: slides + AI voiceover

The default format: a sequence of 1920×1080 slides showing the script's key line, and an AI voice reading the script. `scripts/render-video.mjs` builds it locally from `script.md`: Kokoro voice (`scripts/tts.py`), Playwright for the slides, ffmpeg for the MP4 (slow push-ins and crossfades from pace 3). No footage, no presenter, no upload. Look, pace and voice come from `$W/style.json` (SKILL.md §1b).

A **Short** (SKILL.md §9) uses the same cues at 1080×1920 (`"format": "short"`): see [shorts-playbook.md](shorts-playbook.md) for its sections, safe zone, captions and picture framing.

## How slides attach to the script

`script.md` is the single source. A `> SLIDE {json}` cue (JSON on one line) starts a slide; every spoken line after it, until the next cue, is that slide's voiceover. Spoken text before the first cue of a section is an error. A chapter card (silent, 2.2 s) is inserted automatically before each `## [IDEA n]`. `script-stats.mjs` ignores the cues; `teleprompter.txt` stays clean.

```markdown
## [IDEA 1] Plan the questions, not the pages

> SLIDE {"layout":"statement","text":"A help center is a list of\nquestions your users already ask.","highlight":"questions"}

A help center isn't pages. It's a list of questions your users already ask.
One article answers one question. That's the whole rule.

> SLIDE {"layout":"table","title":"Our planning sheet (real rows)","columns":["Title","Question","Status"],"rows":[["Invite teammates","How do I invite my team?","[published]"]]}

So before writing a single article, we built a sheet.
```

**Reveal a list** (pace 3+): a `points` cue with `"reveal": "build"` (list grows one point at a time, earlier ones ticked) or `"reveal": "one"` (each point gets its own full-screen `point` slide) is split by the renderer. It needs **exactly one spoken line per point**, in order; anything else exits 2.

```markdown
> SLIDE {"layout":"points","title":"Three rules","points":["One question per article","Real user words","Ship small"],"reveal":"one"}

First: one article answers one question.
Second: use the words your users actually type.
Third: ship small, and ship often.
```

## Layouts

- **Text:** `statement` (the line to remember; `text` with `\n`, exact-substring `highlight`, `sub`, `theme:"dark"` for punches), `word` (1–3 huge words, pace 4–5), `quote` (`text`, `by`), `point` (one point full-screen; what `reveal:"one"` makes), `points` (lists/steps, ≤5, `current`/`done`), `subscribe`, `end` (below), `chapter` (automatic; don't write it).
- **Data and artifacts (proof):** `number` (one real number or before → after), `meter` (bars that fill, ≤4), `grid` (a wall of 4–24 cards narrowing to a `focus`), `versus` (two sides, optional ball/bar demo, `win`), `table` (real rows ≤8; a `"[text]"` cell is a pill), `doc` (real text ≤10 lines, `on` highlights), `fields` (a real record), `chat` (a copyable prompt), `image` (a real screenshot/picture from `$W`), `screen` (a real product screen, animated; proof).
- **Drawn:** `flow` (diagram of how things connect), `scene` (flat-vector characters), `illustration` (generated picture, full-bleed; only with generated illustrations on), `doodle` (hand-drawn MS Paint-style, paint look), `mock` (UI recreated in the look, labelled "Recreated from …"; never proof).

## Pace (1–6)

Chosen in §1b, stored as `pace` (`--pace` overrides); sets cue density, cuts and motion:

| Pace | Feel | Max s a slide | How to write cues | Transition | Motion |
| --- | --- | --- | --- | --- | --- |
| 1 | lecture | 20 | a cue per 1–3 spoken lines | cut | none |
| 2 | calm (first draft) | 15 | a cue per 1–2 lines; lists as one `points` slide stepping `current` | cut | none |
| 3 | balanced | 10 | lists as `reveal:"build"`; a `statement` for each turn | 0.25 s crossfade | slow push-in on statement, chapter, quote, word, point, number |
| 4 | lively | 7 | a cue per line; lists as `reveal:"one"`; a dark `word` at each catch | 0.2 s crossfade | slow push-in on every slide |
| 5 | fast | 5 | a visual per sentence; a `word`/`number` pattern break every ~30 s; artifacts split across slides | 0.15 s crossfades, cuts on `word` | push-in, punch-in on `word` |
| 6 | overload | 2.5 | a visual per clause: a new cue every 1.5–2.5 s, mid-sentence too; `over`/`pin` on the slides that carry the story | cuts | punch-in on every slide (none on a slide with a pin) |

**Pace 6** cuts mid-sentence, so a slide whose voiceover stops before the sentence ends (no `.` `!` `?` `…` ending its last line) is **voiced together with the next slide**: one take for the whole sentence, each slide getting its share by word timing. Only inside a section, with the same `> TONE`, never across a `> BEAT`; a run is never cut by `--first`. The checker warns about slides under ≈0.6 s. A pinned slide has no push-in, so the pin stays steady.

In Story teller mode the sentence sets the cut instead. A slide over the max is a warning; at pace 3+ over 1.3× the max exits 2 (split it). Higher pace never means more words: the same script, cut into more pictures. Subscribe and end slides are exempt. One idea, three points, ~25 s: pace 2 = `points` stepping `current`, then a `doc`; pace 4 = chapter, three `point` slides, `doc`, dark `word`.

## Look

Every look is a preset folder in `../styles/` (`style.json` + `style.md` + local reference `images/`; see `styles/README.md`); `$W/style.json` names it with `"preset"` and can override any field.

- **`brand`**: the channel's palette, fonts and logo from the project config (`look`), logo/wordmark top-right, progress bar, "Idea n of N" labels.
- **`story`** (no branding): `theme` replaces palette/fonts; no logo/wordmark/progress, quieter labels ("Chapter n"), grain + vignette. Narrative scripts: more `statement`/`word`/`quote`, fewer lists. Inspiration images are a **style reference only**, never on screen; proof stays real, in theme colours.
- **`paint`** (`"texture": "paint"`): MS Paint hand-drawn — white canvas, hand lettering, wobbly borders, marker highlight, `doodle` slides (illustrations, never a fake real screen).
- **`soft`** (`"texture": "soft"`, e.g. `illustrated-explainer`): clean vignette, no grain, for flat-vector pictures; `theme.outline` sets character line width.
- **Own CSS** (`theme.css`): a look's own rules after the built-in styles, for what colour/font roles can't say. Keep it to the look; layout logic stays in `slide.html`. Selectors and extension points (new doodle/world): [video-layouts-detail.md](video-layouts-detail.md).

## Pictures

`scene`, `illustration` and `doodle` are **illustrations, never proof**: a situation or metaphor, never a product screen, a real person, real data or an AI output. Cast, backgrounds, layers, camera and marks: [video-pictures-detail.md](video-pictures-detail.md).

- **`scene`** (always available, free, no network): flat vector art from `assets/scenes.js` in the theme's colours. Cast ≤3 (`ghost` mascot, `person`, `robot`; nine poses in the detail file), optional `say` bubble (≤8 words), props ≤3, backgrounds `plain`·`desk`·`office`·`city`·`night`·`hills`·`stage`·`space`, layered `aurora`·`sea`·`dawn`, or a generated `{"prompt": "…"}`. In `"imageMode": "day"` pick day backgrounds and keep the dark ones for the one moment where dark is the point. About one slide in five; never two scenes in a row with the same background and cast.

```markdown
> SLIDE {"layout":"scene","bg":"office","cast":[{"who":"person","pose":"shrug","say":"Why did it do that?"},"robot:think"],"props":["server"]}
```

- **`illustration`** (only when generated illustrations were chosen in §1b): `scripts/gen-images.mjs` sends the cue's `prompt` with the look's image style to the OpenAI Image API (1536×864; `OPENAI_API_KEY`). Prompt a scene, never words to render — the slide adds text. Match `imageMode` (daylight in `day`; night only for a night line). Until the picture exists, `--slides` shows a placeholder and the full render exits 2. Use for the two or three moments that deserve a richer picture, not as wallpaper; in Story teller mode every sentence gets one.
- **Illustrated worlds:** layered backgrounds/illustrations with parallax `camera` (`drift`·`push`·`pull`·`pan-left/right`·`rise`·`sink`·`{"to":[x,y],"zoom":…}`·`none`), `fx` particles (`snow`·`dust`·`bokeh`·`stars`·`sparkle`·`rain`·`embers`), and `marks` (pin/ring/path/arrow/tag in the 1920×1080 frame, ≤5, ordered as the voice mentions them). Drawings over an illustration, not data.

## Product screens (`screen`, `mock`)

The real screen in a frame, camera pushing into the option the voice names, spotlight, clicking cursor, real result fading in. Capture/redaction/moves/`mock` format: [video-screens-detail.md](video-screens-detail.md).

- **`screen`**: a real screenshot, captured by `scripts/capture-screens.mjs` (public pages, logged-in apps, help-center/docs images, files you have), with a source credit under the frame. Proof, like `doc`/`table`.
- **`mock`**: UI recreated in the look's colours/fonts from real labels, when a real shot can't be had or the look needs it drawn. Always carries "✎ Recreated from <app> · illustrative UI"; never an idea's proof.
- One cue per line that points at something, one `move` each (`zoom` → `spot` → `cursor` → `click` → `then`). A cue without `shot`/`src`/`page` continues the previous screen. Redact before capture; read every picture anyway.

## Story teller mode

`"mode": "storyteller"` in `style.json` (asked in §1b; any look): **a generated illustration for every sentence**, picture following voice like a picture book. Needs generated illustrations or your own `src` pictures. Not the `story` look (colours/chrome). Full rules: [video-storyteller-detail.md](video-storyteller-detail.md).

- One sentence, one line, one picture: every spoken line is a single sentence with its own `illustration` cue above it; the checker/renderer stop on violations. Subscribe/end exempt.
- The prompt draws the sentence as a concrete shot; abstract lines get their metaphor; never words in the picture. Light follows `imageMode`.
- Recurring characters/places are described once in `style.json` `characters` and named in prompts as `{Maya}`; an unknown name stops the checker/generator, and editing a description regenerates every picture naming it.
- Proof stays real (`number`/`table`/`doc`/`chat`, about one sentence in five at most). A picture holds for its sentence, up to 12 s (render stops past ~15 s: split the sentence); pictures dissolve (0.3 s) and push in, camera `auto` by default.
- Budget pictures: ~100 for 8 min, 150 for 12, 250 for 20; `--dry-run` gives the exact count before billing; identical prompts generate once.

## Diagrams (`flow`)

Boxes/arrows for **how things connect** (process, cause/effect, loop, concept+parts); replaces `points` when items lead into each other. Shapes `auto`/`cycle`/`hub`; nodes ≤7, 1–5 words; links `[from, to, label?]`; `"reveal": "build"` = one box per spoken line. A drawing of an idea, not data. Details: [video-layouts-detail.md](video-layouts-detail.md).

## Animation

`"animate": "auto"` in `style.json` (asked in §1b; `--anim auto|off` overrides) films each slide frame by frame: entrance over the voice's start, then hold (scenes idle-loop). The last frame is the still slide, so `--slides` shows what the viewer sees. Entrances ≤1.6 s and ≤60% of the slide; a slide continuing the previous one animates only what changed; `"animate": false` on a cue keeps it still. Text entrances (`rise` default · `words` · `zoom-in` · `zoom-out` · `focus` · `auto`) via `"entrance"` in `style.json`/`--entrance`/per cue. Camera/particle slides are filmed for the whole slide and cost ~1.5 s of render per second of slide. `--preview s004,s012` renders single slides as short MP4s; `--first [30]` renders the opening for approval before the full render (SKILL.md §5b), reusing its cached voice/clips. Per-layout entrances and clip caching: [video-animation-detail.md](video-animation-detail.md).

## Overlays and pins

Optional per cue, same in a long video and a Short (`scripts/overlays.mjs` checks them; `script-stats.mjs` runs the same checks). Full fields, `steps:"auto"` and `sidekick` settings: [video-overlays-detail.md](video-overlays-detail.md).

- **`over`**: an item (or list) drawn over the slide, popping in at `at` — a word of that slide's voiceover or seconds after it starts. Types: `sticker` (tilted punchline), `chip` (pill tag), `card` (dark aside), `meter` (filling bar), `steps` (stepper), `character` (mascot/person/robot in a corner). Each takes `pos`. They may cover slide text — keep them off words the viewer must read.
- **`pin`**: an item with an `id` that stays on screen across slides until `unpin` (id, list, or `true`; chapter/subscribe/end don't show it). A later `pin` with the same `id` changes only what it gives (a meter fills to the new value; a stepper steps; a character changes pose). A pin never covers the heading, label or wordmark — the render stops and says so.
- A slide with an overlay, or a pin coming in/changing, is filmed frame by frame even with animations off.

## Captions and sound

Both off by default in a long video; details in [video-overlays-detail.md](video-overlays-detail.md).

- **Captions** (`"captions"`): `auto` (chunk in a Short, none long) · `chunk` (2–4 words) · `karaoke` (word by word, spoken word accented, `**emphasis**` boxed) · `pill` (each word pops in) · `off`. Burned in, in the look's display font; long-video band y ≈900–1030 (slides keep clear), Short band y ≈1270–1440. Wrap boxed words in `**…**` in the spoken line; the voice and `.srt` never show the marks. Word timing is estimated from each take's real length.
- **`"sfx"`**: `off` · `light` (pops/ticks/dings on overlays, pins, `word`, grid/versus moments) · `on` (also a whoosh per slide; best pace 5–6). A cue/overlay/pin `"sfx"` overrides. Synthesised with ffmpeg, nothing to license; `"sfxVolume"` default 0.5.
- **`"music"`**: a user-supplied file with rights to it, looped, faded, ducked under the voice; `"musicVolume"` default 0.15.

## Subscribe and end screen

- **`subscribe`** draws today's YouTube channel row in dark mode from `channel.md` (avatar, name, `@handle`, Subscribe and like/dislike pills), and the renderer clicks it over its voiceover: resting 40%, cursor on pill 15%, grey **Subscribed** with bell 45%. Use for the mid-hook ask (and outro if it isn't just the end slide).
- **`end`** is a clean background with two soft shapes where Studio's "1 video, 1 subscribe" template puts its elements, and no labels (YouTube doesn't fill them in; the user adds elements in Studio). Held at least 20 s.

## Rules

- **Slide length follows the pace** (table above). The contact sheet (`video/sheet.png`) prints every frame's duration and flags over-long slides with ⚠.
- **Show, don't transcribe.** The slide carries the key phrase, number or artifact, never the paragraph being read.
- **Pictures are illustrations** (above); they never count as proof and never depict a real screen, person, data or AI output.
- **Proof is a real artifact.** Every idea needs at least one `table`, `doc`, `fields`, `chat`, `image` or `screen` slide from real material. A treated screenshot (`tint`/`duotone`/`sketch`) is still real. Never pass off a drawn screen as real or invent an AI output: a recreated UI is a labelled `mock`, never the proof; if a needed screenshot can't be got, say so and use a `mock` or the artifact's text. Label anything illustrative (`"file":"draft format (illustration)"`).
- **Other people's products**: show screens for commentary/teaching with the capture's source credit; no logos/screens as the thumbnail's main picture without a reason, never implying endorsement.
- **No customer data**: no real customer names, emails or conversation text; demo account in screenshots, blur the rest.
- Mix layouts: no more than three of the same layout in a row. Dark `statement` slides mark catches and turns.
- **Real screenshots** via `capture-screens.mjs` onto `screen` slides (logged-in page: user signs in once with `--login`), or in `$W/assets/` on an `image` slide when they don't need to move. If a host is blocked, say so and ask the user to drop the PNG in `$W/assets/`.

## Voice

Kokoro (82M, Apache-2.0 weights; fine for a monetised channel), offline, set up once into `<workspace>/.tts/` (~120 MB, gitignored) by `render-video.mjs` itself. Defaults: voice `af_heart`, pace 2, speed 0.92 Kokoro (≈185 wpm) / 1.1 cloud, `gap` 0.1 s after each slide, `sectionGap` 0.3, `maxPause` 0.2 inside a slide, `beat` ≈0.6 (3×`maxPause`), `expressive` 1. Flags, voice candidates, paid providers (OpenAI/ElevenLabs), beats and tones in full: [video-voice-detail.md](video-voice-detail.md).

**The voice keeps going.** Nothing on screen makes it wait: a chapter card shows over its idea's first line (1.8 s), crossfades run under the voice, only a breath (`gap`) between slides. Pauses inside a take are cut to `maxPause` from the kept raw take, so changing the setting re-cuts without re-speaking. The only longer silences are **beats** (after a line that must land: `> BEAT`, and each section's last line but the outro) and the end slide's 20 s. Set `"gap": 0` for no breaks; write bridges instead of relying on silence.

**Tones.** `> TONE <name>` gives the line below its own delivery (pause before, speed, pause cap; paid voices act it too). `"expressive"` scales it (0 off, 1 default, 1.5 dramatic); only toned lines re-speak when it changes. The render prints tone counts and warns when there are none.

Only changed lines are re-spoken (cached per slide). Write numbers and symbols as they should be said ("a hundred and twenty-eight"); the voice reads `→` and `/` badly.

## Render

```bash
node ${CLAUDE_SKILL_DIR}/scripts/render-video.mjs $W --slides   # slides + sheet only, ~10 s
node ${CLAUDE_SKILL_DIR}/scripts/render-video.mjs $W            # voice + MP4, ~6 min for 13 min at pace 1–2, longer at 3–5
```

Outputs: `$W/out/video.mp4` (1920×1080, 30 fps, H.264 + AAC, −16 LUFS, ≈2 MB/min), `$W/out/video.srt`, `$W/out/chapters.txt` (**real** chapter times — use these in the description, not estimates). Exit 2 = a slide overflows, an image is missing, or a spoken line has no slide.

Check before delivering: read `video/sheet.png` (layout, durations, ⚠); `ffprobe` that video/audio durations match; grab a frame 1 s after each chapter time (that chapter's card); the last 20 s show the end slide. At pace 3+ slides render as cached clips in `$W/video/clips/`, joined with crossfades starting exactly at each slide's timeline time, so voice, subtitles and chapters stay in sync.

## Detail Files

- [video-layouts-detail.md](video-layouts-detail.md) — all layout fields, look kinds/CSS, `flow`; open when writing cues beyond the common layouts, extending a look, or drawing a diagram.
- [video-pictures-detail.md](video-pictures-detail.md) — `scene`/`illustration`, layered worlds, camera/`fx`/`marks`; open when writing picture cues.
- [video-screens-detail.md](video-screens-detail.md) — capture, redaction, moves, frames, `mock` format; open when capturing or recreating a product screen.
- [video-storyteller-detail.md](video-storyteller-detail.md) — Story teller rules, characters, timing, counts; open when `"mode": "storyteller"` is set or being chosen.
- [video-animation-detail.md](video-animation-detail.md) — per-layout/text entrances, filming cost, caching; open when setting `animate`/`entrance` or checking motion.
- [video-overlays-detail.md](video-overlays-detail.md) — `over`/`pin` fields, `steps`/`sidekick`, captions, sound; open when writing overlays/pins or setting captions/sound.
- [video-voice-detail.md](video-voice-detail.md) — flags, pauses/beats/tones, candidates, paid voices; open when choosing/setting the voice or a provider.
