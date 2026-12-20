# Scene library — B-roll, actors, hooks, logos

Detail for `scene-library.md`. Full-screen B-roll, media-card actors, the launch-tweet hook, phone-format app-demo media, and where real logos come from.

## Full-screen B-roll

B-roll is footage shown over the voice to illustrate what is said: the creator's own clips (the street, the desk, the sunset, the app on the phone), screen recordings, photos. It has no voice of its own. Two ways to show it:

- **Full screen** (`spec.broll`): the clip replaces the whole frame for 2 to 5 s while the sentence plays. For a moment, a place, a feeling: "I moved to Bali" over the rice fields, "I worked every night" over the desk at night. It is the strongest way to illustrate and resets attention.
- **As a card** (`actors`): the clip sits on the paper above the camera, with a label. For proof the viewer must read: a screen recording, a result, a UI.

```js
media: {
  sunset: { src: '~/Movies/B-roll/IMG_2507.MOV', from: 0.3, dur: 5, fill: true },        // fill: cropped to 9:16
  desk:   { src: '~/Movies/B-roll/desk.mp4', fill: true, focus: [.5, .35] },             // keep the top of the frame
},
broll: [
  { media: 'sunset', from: 12.4, to: 15.8 },                   // SOURCE seconds, mapped like every time key
  { media: 'desk', from: 31.0, to: 34.2, offset: 1.5, zoom: 0 },
],
```

Rules:

- Method: `broll/references/use.md` (the `broll` skill). Find clips with the B-roll database, never by opening files: `node <skill>/../broll/scripts/broll.mjs search "<english words>" [--portrait] [--min-dur 3] [--json]` (tags are in English; emotions also work in French). Use the hit's `path` as `src` and its `best_start` as `from` (or `offset`). Then `broll.mjs look <ids>` and Read the sheet: a clip goes in only if the image fits the sentence. No good hit: the library does not have it, so use motion design or a generated image, never a random clip.
- Each `broll` entry covers at least the whole sentence it illustrates (2 to 5 s), starts on the word that names it, and leaves at least 5 s of camera or paper between two B-roll stretches unless the beat is a montage.
- Hide captions only if the clip has text of its own; otherwise captions stay on top (they are drawn after the B-roll).
- A clip with no people works anywhere; a clip with the creator on screen (`is_self`) fits "I", "my", "me" sentences.
- After the short is done: `broll.mjs used <slug> <id ...>` so the next shorts prefer fresh clips.
- `prepare` extracts the B-roll frames (they are `media`), so re-run it after adding or changing one.

## Actors (media cards on the paper stage)

```js
{ id, media, offset, from, to, pre, enter: 'right', keys: [[t, [x, y, w]]], labelKeys: [[t, 'Label']],
  dot: 'blue' | 'gray', ringAt, badge: { text, at }, dimAt, ar, mark: { at, dur, rect: [dx, dy, w, h] }, marks: [mark, ...] }
```

- `ar`: card height/width ratio, default `9 / 16`. Use `16 / 9` for phone-format app exports: two 450-wide cards side by side at x 60 and 570 (seam 1240).
- `offset`: seconds into the media clip at `from`. The clip then plays at the short's `speed`.
- `pre`: start the enter animation this many seconds before `from`, so the card is already settled when the word lands. A negative `pre` delays it, which staggers two cards that share a `from`.
- `keys`: position targets. The card is 16:9 (`h = w * 9/16`) and moves with a spring on each key. Keep `w` constant (800): a card that changes size reads as random.
- `labelKeys`: 42 px label above the card (with `dot`), cross-fading with a small slide between labels. Leave 70 px above the card for it.
- `mark`: blue highlighter that sweeps left to right over a phrase inside the card (multiply blend) when the word is spoken. `rect` is in canvas px from the card's top-left. Measure it on a still. `marks` takes several, each on its own spoken word.
- `ringAt`: blue selection ring. `badge`: blue check pill at the top-right corner. `dimAt`: desaturate and fade (the loser).
- Default enter is a rise from below. `enter: 'right'` slides in from the right.
- When one card waits alone for its rival, centre it first (`x = (1080 - w) / 2`) and add a key that moves it aside as the rival enters. Half an empty stage for several seconds reads as a bug.

### Hook: launch tweet + speaker cutout

For "X just came out" hooks, open on the official announcement with the speaker cut out underneath, from frame 1.

- Capture the tweet crisp: `DEV_BROWSER_ISOLATED=1 dev-browser --browser rec`, CDP `Emulation.setDeviceMetricsOverride` about 390 wide, then `Page.captureScreenshot {clip: {...boundingBox, scale: 3}, captureBeyondViewport: true}`. An element screenshot stays at 2x whatever the DPR. Crop out embedded video thumbnails (they are blurry) and keep the header, text and the views line. A single PNG as `media` gives one frame, which is fine.
- If the only capture is a desktop screenshot, the body text lands around 25 px on a 960 card: unreadable. Rebuild it with the native `tweet` scene instead (`scene-library-special.md`), which sets the body at 40 px.
- Spec: `layout.keys: [[0, 1920], [<end>, 1240]]`, a tweet actor at `[60, 190, 960]` with `ar` = h/w of the PNG, `cutout: {from: 0, to: <end>}`, and a `mark` on the product name. Hide captions over the tweet's first seconds.
- Hand-off (automatic): when the cutout's `to` meets the seam key that leaves 1920 for a split, the camera band does not rise from the bottom. The seam switches at once, the room fades in around the creator, and the cutout glides onto the camera framing (same pixels), so he never leaves the screen. The creator: "je disparais par le bas et je réapparais par le bas, c'est étrange". Keep the cutout `to` equal to that seam key time. `cutout.handoff: false` restores the old drop-out exit.
- The cutout comes from `engine/matte.swift` (Apple Vision person segmentation, accurate, EMA-smoothed mask, soft edge). `prepare` runs it only on the cutout range and writes masks to `frames/matte/`; the runtime composites them over the cam frames. Nothing to install; about 30 fps on the Neural Engine, cached by frame content (`references/performance.md`).

### Media for app demos: phone-format exports, never desktop tool UIs

Shorts are watched on phones. Record each generated app directly at a mobile viewport, never through a compare dashboard or desktop UI.

- Use dev-browser headed (`DEV_BROWSER_ISOLATED=1 dev-browser --browser rec`), because WebGL needs a real window. Then send CDP `Emulation.setDeviceMetricsOverride` `{width: 390, height: 693, deviceScaleFactor: 2, mobile: true}`, which gives 780x1386 frames.
- Run a screenshot loop and log the timestamps. Assemble the frames with the ffmpeg concat demuxer using per-frame durations, then `fps=30`, crf 18. CDP screencast is throttled in a hidden window, so don't use it.
- Heavy 3D only reaches about 8 fps this way. Slow the app down (for example its 0.25x control), record 4x longer, and divide the timestamps by 4.

## Real logos (always)

Any `logo` (tiles item, pipeline header and rows) or actor `labelLogo` that is a project image path (`assets/logos/<name>.png`) draws the real icon, rounded like an app icon. Every named product, tool or app gets its real logo, never a letter glyph. Glyphs are only for generic ideas (CRM, infinity).
Where to find them: App Store icons first (`https://itunes.apple.com/search?term=<app>&entity=software` -> `artworkUrl512`, swap `.jpg` for `.png`), then the product's GitHub `assets/` (icon-master.svg), then the site's `apple-touch-icon` / favicon.svg. Rasterize SVGs to 512 px PNG. Check every icon on a contact sheet before using it (GitHub org avatars are often not the product logo).
