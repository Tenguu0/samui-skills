# Scene library — motion-design film, faceless, and special scenes

Detail for `scene-library.md`. The `md*` motion-design film beats, `pipeline`, `comment`, `tweet`, `article`, audio ceiling, `usage`, `chip`, `cta`, `camTile`, `camSplit`, the faceless scenes, the rejected clean layout, adding a scene, `crashWall` and `masterCard`. `capStyles` is in `scene-library-captions.md`.

## Motion-design film (full paper, seam 1920): mdGrid, mdIntro, mdRec, mdWave, mdCut, mdVision, mdDiffuse, mdCode, mdStills, mdRender, mdAssemble
A narrated "how it was made" film, played during a `pause` with layout `[['p+0', 0], ['p+0.75', 1920], ['p+X', 0]]` and the pause badge parked top right (`[964, 296, 52]`) as a progress ring. Each beat slides in from the right and leaves to the left, back to back, so the beats read as one camera move. Every beat takes `step: {n, of: 5, title, sub, logo}` (blue disc + 80 px title at y 430, 5-segment progress rail at y 290, faint giant numeral) and `y: 600` for its content, which then fills about 600 to 1550. A `step.logo` image path draws the real icon right after the title (the giant numeral stays). The beats also work as a whole short with no pause (layout `[[0, 1920]]`). Time each beat on the narrator's words (`p+X` from words.md) and hide captions over the whole pause.
- `mdGrid {from, to}` drifting dot grid behind the film.
- `mdIntro {y: 700, title, sub: {text, at, to, emph}}` logo tile on a turning sunburst with rings, 150 px title, sub words landing on the narrator's words.
- `mdRec {media, offset, clock, stamp: {text, at}}` the raw take playing in a 960x540 card with REC pill and a running timecode up to `clock` s, then a stamp.
- `mdWave {sweepFrom, sweepTo, markAt, words: [[word, sourceSeconds]]}` waveform, sweeping playhead, each word drops into a timestamp list; `markAt` highlights the hundredths in blue.
- `mdCut {markAt, closeAt, speedAt, speed: '+15 %', factor, clock: {start, stop, at, endAt}}` waveform with silences: they get a dashed blue box at `markAt`, collapse at `closeAt`, the speech squashes by `1/factor` with the `speed` stamp at `speedAt`, then a big mono clock counts `start` to `stop` seconds (m:ss) from `at` to `endAt`. The clock keys are `start`/`stop`, never `from`/`to` (those would be time-mapped).
- `mdVision {frameAt, scanFrom, scanTo, flipAt, frames: [a, b]}` one camera frame; a scan line turns the room into a checkerboard with a blue-outlined cutout, then a flip-book counter. `w` (default 940) shrinks the card when captions sit below. `frameAt` (source time) must lie inside a `cutout` range so its matte exists; `frames` = the real matted frame count from the prepare log.
- `mdDiffuse {src, prompt: {text, from, to}, genFrom, sharpAt}` a typed prompt, then the image resolves from coarse noisy pixels to sharp with a flash.
- `mdCode {file, lines: [{text, at, dur, fx: 'xylo' | 'snap' | 'birds' | 'bass'}]}` an editor typing syntax-coloured lines; each finished line plays its `fx` (cues) with notes floating up, and an equaliser below grows with every line (`eq: false` hides it, `notes: false` drops the floating notes).
- `mdStills {enterAt, scanFrom, flagAt, flag, fixAt}` a 4x2 grid of mini shorts (paper card + camera + caption pill); a loupe snakes across them, at `flagAt` thumb `flag` (0 to 7) gets a blue ring and a "!" (its caption overflows), the others dim, and at `fixAt` the caption slides into place and the badge turns into a check.
- `mdRender {total, renderFrom, renderTo, url, bars: [{label, value, frac, at, blue}]}` a browser window rendering a mini short, image counter up to `total` with a progress bar, then comparison bars (e.g. video length vs render time).
- `mdAssemble {flyFrom, stagger, playFrom, playTo, stamp, tracks: [{label, clips: [[a, b]], cam | text}]}` clips fly in from everywhere and snap onto their tracks (cam thumbnails, waveforms, "Aa" caption pills), then a playhead runs.

## pipeline
`{y, header: {text, at, glyph | logo}, rows: [{glyph | logo, mono, title, sub, at, blue}]}` (`header.glyph` replaces the default Claude logo in the header tile) "who did what": a live voice meter in the header pulses while the narrator speaks, rows land on the narrator's words (`'p+X'` from words.md) with a check.

## comment (over)
`{layer: 'over', from, y: 1480, placeholder, typed, clickAt, typeFrom, typeTo, sendAt, button: 'Publier'}` a comment composer CTA with the camera avatar; the pointer focuses it, types `typed` and hits Publier. Use for "dis-moi en commentaire".

## tweet
```js
{ rect: [60, 230, 960], avatar: 'avatar', name, handle, verified: true, text, size: 40,
  footer: '2:41 PM · Sep 29, 2026 · **642.1K** Views', marks: [{ at, text, dur: .7 }],
  media: 'clip', offset: 0, mediaKeys: [[at, offset, 'clipB']], mediaAr: 9/16 }   // optional attached video/image
```
A native X post rebuilt on a paper sheet: 88 px avatar (a `media` key, 176 px PNG), name 40/800, verified badge, handle, X logo, body at `size` 40, hairline and footer. `**bold**` runs work in `text` and `footer`. Each `marks` entry sweeps a blue highlighter over the first occurrence of `text` (line by line) when it is spoken. Height comes from the text, so pick the seam from a still: about 960 for a 4-line post, 1100 to 1240 for 6 to 8 lines. Spread one long thread over several `tweet` scenes (one per point) with a shared base object.
`media` embeds the tweet's own video under the text, like X does. It runs full width with radius 22, at `mediaAr` = height/width (default 9/16, a 16:9 video). The clip plays from `offset` (clip seconds) when the scene starts. `mediaKeys` re-cues it on spoken words: each `[at, offset, id?]` restarts at `offset` and can swap to another media key. Split one long launch video into several `media` entries (`from`/`dur`) and cue the best shot for each sentence. With a 16/9 video the card is about 966 px for 3 lines of text and 1020 for 4, so use seam 1240 to 1300.

## article
```js
{ rect: [60, 0, 960], center: true, logo: 'assets/logos/fortune.png', outlet: 'Fortune', date: '21 juil. 2026',
  kicker: 'AI', headline, headSize: 54, hlMark: { at, dur: .8 }, quote, quoteSize: 38, by: 'Arthur Mensch, CEO de Mistral',
  marks: [{ at, text, dur: .7 }], read: { from, to } }
```
A press source rebuilt natively, never a page screenshot. The card holds an outlet row (64 px logo, name, optional kicker chip, date on the right), a hairline, the headline (a highlighter sweeps it at `hlMark.at`), an optional pulled quote behind a blue rule (`marks` highlight phrases as they are spoken, `read` greys the words not yet said), and the attribution. `center: true` centres the card vertically on the stage. Use the real outlet, headline, date and quote. Leave on screen 6 to 8 s, or 7 to 10 s with a quote.

## Audio ceiling
If the `final` QC shows a true peak above -1 dBTP (AAC overs on dense music), set `mix: { ceil: -2.5 }` (limiter ceiling in dBFS, default -1.5) and rerun `audio` + `final`.

## usage
```js
{ rect: [60, 250, 960], title: 'Plan usage limits · Max (20x)', logo: 'assets/logos/claude.png' /* optional, left of the title */,
  rows: [{ label, sub, value: .03, fill: { value: 1, at, sub: 'Limit reached' }, mark: { at, to } }] }
```
A settings popup of usage meters (label 44, sub 34, % right, 16 px bar). `fill` animates a row's bar and % to `fill.value` at `at` and cross-fades the sub to `fill.sub`; a full bar turns ink. `mark` tints and rings the row from `at` to `to`. 168 px per row, so 3 rows fit above seam 1100.

## chip
`{y, text, size: 44, blue}`: a standalone label. Rarely needed, since captions already do this job.

## cta
`{layer: 'over', name, sub, button, done, clickAt, y: 1420, avatar}`. Texts left out come from the profile (Style layer in `scene-library.md`). A long name or sub shrinks to stay clear of the button.
A profile card with the avatar cropped from the camera (`avatar: 'assets/images/mascot-avatar.jpg'` puts a picture there instead: faceless styles, never the camera face). The pointer flies in, and the button morphs to a check and `done`. Hide captions from `from` to the end.

## camTile (over)
`{layer: 'over', from, to, pre, w: 460, h: 580, keys: [[t, [cx, cy]]], labelKeys: [[t, 'En haut']]}`. The camera as a framed tile on full paper (seam 1920) that glides to each key; the label chip sits mirrored across the screen centre. For "put my camera top / bottom / left / right".

## camSplit (over)
`{layer: 'over', from, to, h: 820, enterFrom: 1240, dur: .7}`. On full paper (layout key `[from, 1920, 400]`), the camera panel rises from `enterFrom` to the top `0..h` with a torn bottom edge and a soft shadow, keeping the face framed. The paper below is free for an image (the masterclass, a product): put it on a `layer: 'over'` board after this scene, and `captions.yKeys` on the seam. For "split screen, moi en haut, X en dessous".

## Faceless (no camera)
For an audio-only video, the speaker is a die-cut sticker of their head (`engine/lib/scenes-faceless.js`, full parameters in its header). Layout `[[0, 1920]]`, `captions.paperY` ~1580.
- `paperFlow {from: 0, to: 99}` first in `scenes`: textured paper that drifts and breathes all video long, a few paper cut-outs floating near the edges.
- `talkHead {face, emo: [{from, to, img}], posKeys [[t, [x, top, w]]], body, crew}`: the head floats and nods on every word, livelier while words are spoken. No lip-sync: one face at a time, `emo` swaps it on emotional beats. `body {at, armsAt, danceAt, shirt, bpm}` grows a paper-cut body and starts a disco dance; `crew` adds friends' sticker heads that pop in and dance. Put it after the floor so dancers stand on it.
- `bgPattern {from, to, keys: [[t, 'squares' | 'diamonds' | 'stripes' | 'none']], x 540, y 1500, a 1}`: the paper background changes pattern on the beat (blue-tint checker, harlequin diamonds, vertical stripes, drifting slowly); each new one wipes in as a circle growing from (x, y). Put it right after `paperFlow`. For "change the background".
- `disco {from, at, y, r, spotsAt}` mirror ball lowering on its string, light spots on the paper. `dancefloor {from, at, y0, bpm}` perspective tiles lighting on the beat. Both need a `from`.
- `mascot {idle, talk: [imgs], poses: [{at, to, img, flip}], posKeys [[t, [x, footY, h]]], jumps: [{at}], headOnlySpans, hueSpans, dance: {at, to, imgs, bpm, beats 2}, crew: [{at, to, imgs, x, footY, h, phase}], sizes: {img: k}}`: a full-body cartoon mascot (preferred over photo heads, which look weird animated). One drawing per beat: `talk` drawings alternate per phrase, `poses` override them on gags, `dance` cycles drawings on the beat until its optional `to` (crew members also take `to` and sink back under the floor). Every swap lands with a squash and stretch, words nod it, `jumps` hop it. `headOnlySpans` cuts the body off at the chin (floating head gag), `hueSpans` cycles its colors. `posKeys` moves and resizes it (springs between keys): keep it alive, walking next to the card it talks about and growing or shrinking with the beat. Pointing poses (`m-point-side`, `m-present`, `m-point-up-side`) point to the right; `flip: true` on a pose mirrors it to point left. `teleport: true` (the Mascotte style default, the creator finds running and leaping weird): every posKeys move wider than 80 px is a teleport instead, he zips thin and vanishes in 0.1 s before the key, a paper poof cloud marks both spots, and he springs back at the new place (size and footY snap with him; smaller moves still spring). Move him only when the beat needs it (a reveal, an element that takes his spot, a hero moment) and let him point from where he stands the rest of the time. Without `teleport`, every move wider than 80 px is an automatic cartoon leap: crouch before, arc, lean into the move, marker speed lines, paper dust on landing; `travelPose` (a running drawing facing right, auto-flipped to the direction) replaces the pose mid-air. `airPose` shows during `jumps` that stay in place, `dust: false` turns the puffs and poofs off. Never put a `jump` just before a move. Pose PNGs are one 3:4 frame, feet at 95%. The `setup-faceless` skill makes them: `scripts/avatar.mjs poses` draws a pose pack from the avatar (engine `images.mjs --raw`, the design as `refs`) and cuts it (`scripts/cutout.mjs --canvas`), `avatar.mjs pose <m-name> "<acting>"` adds one pose to a style.
- `bills {from, at, to, n}` paper dollar bills flutter down (money gag). `confetti {from, at, to, x, y, n, power}` paper confetti burst.

## Clean layout: slide (stage)
Rejected by the creator on 2026-10-07 (camera always at the bottom, too much text): never use it for his shorts; his look is the paper stage with `layout.frame`. Kept only as engine code. With `layout.card` (style the creator Clean, reference `shorts/short-claude-5x-value-clean/`), one `slide` = one idea held 6 to 20 s. Full parameters in the header of `engine/lib/scenes-clean.js`.
- `{type: 'slide', from, to, pre, eyebrow, title: [l1, l2], hl: ['word'], size: 90, items: [...]}`: blue eyebrow at y 231, a heavy 2-line headline that auto-shrinks to 960 px (words in `hl` turn blue), then white glass cards in the zone y 500 to 890 (the caption pill sits at ~968, keep items above it). The slide blurs out at `to` while the next one blurs in.
- Items (absolute 1080 px coords), each with `at`, `outAt`, `dimAt`, `ringAt`:
  - `row`: logo, title, sub, pill; `strikeAt` strikes the title and swaps the pill for `pillAlt`.
  - `stat`: logo, name, plan, a big counter (`value`, `countAt`, `until`), sub, `badge` pill bottom right (`badgeAt`, `badgeTop`). `ghost: true` = a pale "?" card from `ghostAt` that fills in at `at`.
  - `bars`: one glass row per entry, with a track and a counter (`countAt`, `until`, `win` = blue).
  - Smaller kinds: `tweet` (one line), `logo` (`tile: true` = glass tile, `label`), `img`, `pill`, `text`, `arrow`, `card`.
- Name count times `countAt` / `until` (mapped). Never give a value field an `At` / `From` / `To` suffix.
- With `sfx.appear: 'slide'`, each slide and each item gets a soft paper slide and nothing else (no ticks, pops or bells).

## Adding a scene

Add `const myScene = { draw(R, s, t) {...} }` (optional `needs(s, t, U)` returns `[mediaId, clipTime]` pairs or raw URLs: `'/p/assets/…'`, `U.cam(t)`, `U.cut(t)`; read them back with `R.frame()` / `R.img()`) to `engine/lib/scenes.js` and register it in `SCENES`. Use `env()` for enter/exit, `rise()` for elements, and `S()` / `track()` for motion. Add matching sounds in `engine/lib/cues.js`. Name time params with the `At`/`From`/`To` convention.

## crashWall (scenes-crash.js)

A car rams a real 3D brick wall in perspective: road, wall built course by course (each brick a shaded 3D box with ink edges and a ground shadow), the car sticker arrives, revs, rams at `hitAt` and sinks into the hole; the bricks around the impact burst with rigid-body tumbling and settle on the road, the ones above collapse, dust, blue burst, camera shake + zoom punch. Use it for any "crashes into a wall" beat instead of a crash pose image.
`{ type: 'crashWall', from, to, car: 'assets/mascot/m-car.png' (front facing right, bumper at 0.95/0.9 of the image), carH 470, enterAt, buildAt, ramAt, hitAt, lane .8, rows 8, cols 6, brick [120, 56, 62], color '#C8603E', yaw .62, pitch .3, zoom, cx 560, cy 1250, outDx }`. Put a `board` after it for the BOUM text; a `confetti` at about (560, 1060) lands on the impact.

## masterCard (scenes-master.js)

The creator's masterclass card (port of the adMaster ads). Every step optional, keyed on a word: arrowAt (link + arrow), btnAt (button + cursor from cursorFrom), clickAt (press, "Inscription" bar), unlockAt ("Accès débloqué"), playAt..playTo (progress bar, timer, lessons lit then checked). Params: from, to, pre, y 236, eyebrow, title, sub, logo, avatar, badge, badgeAt, lessons [[label, "N min"]], chaptersFrom, chapterStep, linkText, btnText, busyText, unlockText, total, outDx. Faceless: avatar = the mascot image. A title too wide for the room left of the avatar shrinks to fit (never under the avatar). Board items also take rotKeys [[t, rad]].
