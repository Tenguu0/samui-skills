# Scene library — stage and over scenes

Detail for `scene-library.md`. Parameters for `stat`, `race`, `bars`, `columns`, `recap`, `convo`, `scatter`, `tiles`, `title`, `chat`, `switch`, `tree`, `snap`, `xylo`, `sfxtrack`, `popover`, `overlay`, `pin` and `pause`. Common fields and board items are in `scene-library-board.md`.

## stat
`{value: 100, suffix: '%', countFrom, countTo, y, size: 300, chip?: {text, at, y}}`
An odometer count-up in tabular digits, with the suffix in blue. Keep `chip` off when the caption already says the number.

## race
```js
{ header: {text, at}, footer: {text, at, logo}, countFrom, countTo, winnerAt, chip: {text, at, y}, stack,
  panels: [{name, logo: 'openai' | 'claude' | 'codex', media, offset, cost, costSuffix: '+', time /* seconds */, ar: .625}] }
```
Model race, like the "GPT vs Claude" comparison videos on X: one paper panel per model, side by side (stacked on 9:16 or with `stack: true`). Each panel header shows the logo, the name, the elapsed time and a live cost meter; the generation plays below. Panel `effort` (e.g. `'Medium effort'`) is a dark pill pinned top-left on the media: always set it, a comparison without the reasoning effort is useless. Meters run from 0 between `countFrom` and each panel's own finish, scaled to its real `time`, so the faster model stops first and gets a check. At `winnerAt` the cheaper panel gets the blue ring and its price turns blue; `chip` (the verdict, e.g. "1.8× cheaper") lands under the panels, `footer` sits at the bottom in ink2. SFX are automatic (quiet ticks, a pop per finish, a bell on the winner). Build whole videos from `engine/templates/race.js` instead of writing race scenes by hand.

## bars
`{y, rows: [{label, value 0..1, at, blue, dark}], gapAt, gapChip?: {text, at}, tags?: [{text, at, blue}]}`
Horizontal comparison bars (900 px wide, 230 px per row). `gapAt` draws the ghost bar and a bracket showing the difference. `tags` are chips across the top. `dark` fills a non-blue row in ink3, because the default dim grey is too faint on the track. The first row should land within about .3 s of `from`, or the scene shows an empty sheet.

## columns
```js
{ header: {text, at}, sub: {text, at}, base: 1080, y0: 470, colW: 170, gapIn: 30, gapOut: 90, cx: 540, max,   // max auto
  groups: [{ cols: [{name, sub, value, text, at, blue}], ghost: {at, over: 0, of: 1, chip: {text, at}} }] }
```
Grouped vertical columns, like the Artificial Analysis "Cost per task" bar chart. The header sits at y 240 and the sub at y 300, with dotted grid lines and an ink baseline at `base`. Each column rises at `at` and shows its `text` value above it (46/800), its `name` (42/800) under the baseline and its `sub` (36/600 ink3) below that. A group's `ghost` draws the `of` column's height as a dashed blue outline over the `over` column, with a blue ratio chip (for example "5.7x"). Use seam 1320.

## recap
`{rect: [60, 210, 960], rh: 98, header: {text, count, at}, rows: [{title, sub, at}]}`
A numbered list sheet for outros ("the 9 changes"). The header text is 52/800 with `count` in blue on the right. Rows are 98 px each, with a blue number disc, the title at 44/800 and the sub at 36/600 right-aligned. Height is `118 + n*rh + 18`, so 9 rows end around y 1230: use seam 1300 and put the CTA over it at y 1420. Cascade the rows about .14 s apart.

## convo
```js
{ rect: [40, 200, 1000, 1000], title: 'Claude', model: 'Opus 5.5', size: 42, msgs: [
  { who: 'me', text, from, to },                         // blue bubble, words appear on the creator's spoken words
  { who: 'opus', text, at, offs: [0, .19, ...] },         // streamed reply, offs = word starts in its voice clip (1x s)
  { who: 'opus', image: 'assets/media/x.jpg', at, genFrom, sharpAt, size: 560, label: 'Pixel art' } ] }
```
A live Claude thread for "I talk to the AI" shorts. Every message has its final size from the moment it appears and the thread scrolls up as it grows. The image reply resolves from coarse pixels with a `label · N %` chip. Use seam 1240 and hide captions over the bubble ranges (the bubbles are the captions). Opus voices come from `spec.voices`.

## scatter
```js
{ header: {text, at}, sub: {text, at}, plot: {x0: 170, x1: 960, y0: 420, h: 680},
  xRange: [a, b], yRange: [a, b], xTicks, yTicks, xPrefix: '$', xSuffix: 'k', xLabel, yLabel,
  xLog: true,   // log cost axis, like Artificial Analysis
  points: [{label, sub, x, y, at, color: 'blue' | 'ink' | 'gray', side: 'left' | 'right', dx, dy}],   // no label = small grey context dot
  arrows: [{pair: [i, j], at, card: {text, at, dx, dy, w, sub: {text, at}}}],   // arrow from point i to j + fixed-size delta card
  ref, vs, dyAt, dyChip: {text, at}, dxAt, dxChip: {text, at}, ringAt }
```

An X/Y chart (for example intelligence vs cost). Axes grow in and points pop at `at`, with gray used for context points. `ref` and `vs` are point indexes. `dyAt` draws the vertical gap bracket and `dxAt` the horizontal one, each with a chip. `ringAt` rings the `ref` winner. Use seam 1320 so the plot has room.

When the video shows a real chart (Artificial Analysis, a board screenshot), reproduce **that** chart: the same models, the same effort variants and the same arrows. Take the numbers from the page's embedded data (`curl` the page, parse `intelligenceIndex` and `intelligenceIndexCostPerTask`). Never replace them with the headline defaults. Keep context models as unlabeled dots, and label only the models you talk about. Arrow keys must not be named `from`/`to`, because `mapSpec` would remap them as times.

## tiles
`{y, header: {text, at}, items: [{glyph | logo, label, at, strikeAt}]}`
`pre` also shifts the header and items, so a hook tiles scene with `pre: .5` is fully readable at frame 1.
App-icon tiles in a row, with a hand-drawn strike through each. Use them for "no more X, Y, Z".

## title
`{lines: [{text, at, emph, emphAt}]}`
Big centred statement lines. `emph` is the word that turns blue at `emphAt`. Pair it with a `music.breaks` range so the line lands in the air.

## chat
```js
{ rect: [x, y, w, h], newChatAt, focusAt, prompt: { text, from, to }, sendAt, workFrom, workTo,
  result: { media, offset, at, label } }
```
`result` is optional; `workText` sets the working line (default 'Opus 5.5 crée ta vidéo'). `greeting` (default « Qu'est-ce qu'on crée ? ») and `placeholder` (default « Décris ta vidéo… ») set the empty-chat texts. A Claude-style chat: greeting, "+ Nouveau chat" pointer click, focus the composer, word-synced typing over the spoken words between `prompt.from` and `prompt.to`, send, a working bar, then a result card playing `media`. Hide captions over the typing range.

## switch
```js
{ y: 420, tiles: [{logo: 'codex' | 'claude', label}, {glyph, label}], headerKeys: [[t, 'text']], sideKeys: [[t, 0 | 1]], w: 13,
  chips: [{text, at, side: 0 | 1, blue}] }
```
Two tool tiles (250 px) with a toggle between them. The blue knob slides to the active side on each `sideKeys` time, and the active tile gets a blue ring. `headerKeys` cross-fade the header line above. Chips stack under their side and dim with it. Use it for "X vs Y, now I switch". Built-in logos: `claude` (starburst), `codex` (`>_`), an image path (`assets/logos/x.png`, grayed while inactive), anything else via `glyph`. `y: 330` with the full-paper hook cutout, `y: 420` with seam 1240.

## tree
`{rect: [x, y, w], size: 46, lines: [{text: '├── CLAUDE.md', at, link: {text: 'AGENTS.md', at}}]}`
A project folder in JetBrains Mono on a sheet. Tree glyphs render grey, folders (ending in `/`) extra bold, and `link` slides in a blue `→ target` (symlinks). Lines may appear out of order to follow the voice.

## snap (over)
`{layer: 'over', from, origin: [x, y], r: 1}` a finger-snap burst (rays + ring) with a snap sound. Use it on every "je claque des doigts".

## xylo
`{y, notes: ['E', 'G', 'A', 'C'], midi: [76, 79, 81, 84], hitKeys: [[t, barIndex]], restAt}` a paper xylophone. A mallet springs to each bar, the bar lights blue, a note floats up, and a real mallet note plays (SFX bus). Put `hitKeys` on the sung syllables, and `hold` that range so the rhythm survives the silence cutter.

## sfxtrack
`{y, header: {text, at}, tag: {text, at}, rows: [{label, at, sound: 'snap', clips: [[a, b]] (0..1)}], playFrom, playTo}` an audio-editor lane per sound; a playhead sweeps and lights each clip. For "l'IA a créé les bruits".

## popover (over)
`{layer: 'over', from, to, w: 700, keys: [[t, [x, y]]], title, message: {text, from, to}, buttons: ['Annuler', 'OK'], clickAt}` a macOS alert that lands over the camera, follows where the speaker points (keys), types the spoken message word-synced, and the pointer clicks OK. Hide captions over the typing.

## overlay (over)
`{layer: 'over', media, from, to, offset, fade: 0, zoomIn: {scale: 1.5, dur: .3, origin: [x, y]}}` (`zoomIn`: the clip lands scaled up around `origin` and settles to 1 with a quart-out, Nick Saraev's arrival; pair it with hard layout cuts `layout.dur: 0` and an `fx` blur dip on the cut, reference `shorts/short-claude-apps-bureau/`; never name its keys from/to/at, they would be read as times) a full-frame transparent clip (a `media` with `alpha: true`) drawn straight over the frame, under the captions. For an app UI animated over the full-screen camera: write the UI as an HTML page with a `window.setT(t)` that sets every style for an instant, then `short.mjs capture <project> source/<name>.html --dur <s> --alpha` (one screenshot per frame, png-in-mov + `stills/<name>-sheet.jpg`). Build these in parallel with sub-agents: `references/sub-agents.md`. Keep it inside a full-screen stretch (seam 0, at least 5 s): a window move draws the camera card over the `over` layer. Pin the captions above the UI with `captions.yKeys`. The media cache follows the file (size and date): a recaptured clip is re-extracted by the next `prepare`. Example: a comment CTA ("commente skill"): the Instagram Reels UI over the face, a finger taps the comments, types and posts the word, then the DM banners drop in, so the viewer feels they must do it now.

## pin (over)

`{type: 'pin', layer: 'over', front: true, src: 'logos/claude.png', from, to, keys: [[t, [x, y, size], w?]], glow: '#C37044', rot, bob: 6}`

A project image held by the speaker (thuan-aime: the real Claude logo in his open palm). It follows keyed frame positions (image centre in frame px, `size` = its width, `w` follow sharpness, default 30), pops in (.4 → 1.08 → 1 in .25 s) and shrinks out. Measure the palm on stills every .1 s (frame_x = (src_x − crop_x − pan) × scale + 540) and key each one. Pair it with `front: true`, `behindSpans` and a `cam.panKeys` reframe when the hand is outside the 9:16 window.

## pause (over)
`{layer: 'over', from: 'p+0', to: 'p+9.3', keys: [[t, [x, y, r]]]}` a paper pause badge with a blue ring that fills over the pause, morphing to play at `to`. Keep it off the face.
