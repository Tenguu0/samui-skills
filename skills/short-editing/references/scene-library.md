# Scene library

Everything is authored in `source/spec.js` as `window.SPEC = {...}`, with all times in SOURCE seconds (from `files/words.md`). This file is the map: the conventions every spec obeys, which scene or item fits what is said, and where the full parameters live. Open the detail file for a scene before authoring it — parameters, defaults and rejected variants are there, not here.

## Time-key convention (how the engine knows what to map)

`mapSpec` walks the spec and converts SOURCE seconds to SHORT seconds for:

- any number whose key is `at`, `from`, `to`, `until`, or ends in `At`, `From` or `To` (`sendAt`, `countFrom`, `workTo`...)
- the FIRST element of each entry in any array whose key ends in `keys` (`keys`, `labelKeys`...)
- `[a, b]` pairs in `hide` and in any key ending in `spans`
- `'p+X'` strings anywhere a time goes: X seconds into `spec.pause` (the frozen narrator break)
- `'o+X'` strings anywhere a time goes: X seconds into the end card (`spec.outro`)
- `'iK+X'` strings: X seconds into insert K (`spec.inserts`)

These are NOT mapped: `offset`, `dur`, sizes and positions, and everything under `media`, `cam`, `cut` and `tighten`. `music.breaks` and `music.end` are mapped by the audio step.

When you add a new time param, name it `somethingAt` / `somethingFrom` / `somethingTo`, or it will silently stay in source time. The reverse bites too: a non-time value named `to` (a target value, a percentage) gets mapped as a time. Call it `value`. The same trap applies inside scenes: scatter arrow keys and `mdCut` clock keys must not be named `from`/`to`, and `overlay`'s `zoomIn` keys must not be named `from`/`to`/`at`.

A time that falls inside a removed silence snaps to the start of the next kept segment. Prefer word start times.

## Style layer (creator profile)

`short.mjs init` snapshots the creator profile (the nearest local `.short-editing/style.json` from the short's folder up, never `~/.short-editing`, or `engine/templates/style.json` without one) into `source/style.json`. At load the engine layers engine defaults < `source/style.json` < `spec.js` (`engine/lib/style.js`): the profile sets `colors` and `font` (theme), `paper.grain`, and fills `speed`, `tighten`, `captions`, `music` and `mix` key by key, so the spec only writes what differs for this short. A `cta` scene gets `name` from `creator.name` and `sub` / `button` / `done` from `creator.cta`, else the defaults of `creator.lang` (fr: Plus de vidéos, S'abonner, Abonné). No `source/style.json` (older projects): the raw engine defaults in the detail files, unchanged. Schema: `style-schema.md` in this folder.

## Top-level keys

Full parameters for every key are in `scene-library-spec.md`, except `captions` in `scene-library-captions.md`.

- **Frame and camera:** `title`, `format` (`'square'` 1080x1080, `'wide'` 1920x1080, default 1080x1920; hand-placed x values assume 1080 wide, check stills on `wide`), `silent` (+ `duration`), `cam` (crop, eyes, splitZoom, keep, wb, lag), `cam.panKeys`, `layout.keys` (seam y: `960` half, `1240` paper-heavy, `0` full-bleed camera, `1920` paper only), `layout.frame`, `layout.w`, `layout.dur`, `zoom.keys` (1 to 1.15 max, about one punch every 4 s), `grade`, `fx`, `shake`, `glitch`, `vanish`.
- **Speaker treatment:** `cutout` (speaker on the paper, or `mode: 'cam'` magic backgrounds; can be an array mixing both), `behindSpans` (words behind the head; `front: true` scenes stay in front), `iso` (mono/silhouette title cards).
- **Edit and voice:** `speed`, `tighten`, `cut`, `hold`, `bleep`, `thump`, `voices` (extra voice clips in the gaps, pair with `convo`), `pause` (the short stops, grey drain, tape stop; author inside it as `'p+X'`), `inserts` (chapter lines between sentences, `'iK+X'`), `outro` (podcast extracts and YouTube only, never on a short that loops — the creator, 2026-10-28: the frozen end frame is banned, the short restarts instead).
- **Media and scenes:** `media`, `broll`, `actors`, `scenes`.
- **Captions and sound:** `captions`, `music`, `mix`, `sfx` (audio ceiling procedure in `scene-library-special.md`).

Rejected, kept only as engine code: `layout.card`, `header`, and the clean-layout `slide` scene (rejected 2026-10-07, "ça fait du bullshit"). Never use them for the creator's shorts; his look is the paper stage with `layout.frame`. Parameters are in the detail files so old projects still read.

## Common scene fields

`{type, from, to, pre, layer: 'stage' (default) | 'over'}`. `pre` (seconds) makes the scene enter early, so a hook scene at `from: 0` is already on screen at frame 1. Leave `to` off the last scene (never a far-future value like 99: it maps to the end and fades the scene out under the CTA; faceless `paperFlow` with `to: 99` is the documented exception). Stage scenes ride with the paper, while `over` scenes float above the camera (CTA). Enter is a spring rise, and exit is a fade with a small lift. A scene with `front: true` stays in front of the speaker inside `behindSpans`; scene `gate: false` enters on its own `from` even right after another scene's exit.

Captions sit on the seam (clamped to 1400) or at 760 to 1180 when the camera is full-bleed, and hide automatically when there is no speech for more than .55 s. Hide them by hand over typing ranges, bubbles that are the captions, and the CTA.

## Pick the scene from what is said

- **A figure:** `stat` (odometer count-up) or a board `counter`; `usage` for plan-limit meters; `chip` only when captions do not already say it.
- **A comparison:** `bars` (horizontal), `columns` (grouped vertical, seam 1320), `scatter` (X/Y chart — reproduce the real chart's models, efforts and arrows, never headline defaults), `race` (model race panels; build whole videos from `engine/templates/race.js`), `switch` ("X vs Y, now I switch").
- **A list or structure:** `tiles` ("no more X, Y, Z", hand-drawn strike each), `tree` (folder in mono), `recap` (numbered outro list), `pipeline` ("who did what", rows land on the narrator's words).
- **A statement:** `title` (big centred lines, one word turns blue; pair with a `music.breaks` range).
- **A conversation or UI:** `chat` (Claude-style, word-synced typing), `convo` (live thread, pair with `spec.voices`), `popover` (macOS alert over the camera), `overlay` (full-frame transparent HTML clip over full-screen camera), `comment` (comment composer CTA), `sfxtrack` (audio-editor lanes, "l'IA a créé les bruits"), `xylo` (paper xylophone on sung syllables; `hold` that range).
- **A source shown as itself:** `tweet` (native X post rebuilt on paper; use it instead of a desktop screenshot, whose body text lands unreadable), `article` (press card, never a page screenshot; real outlet, headline, date and quote).
- **Over the camera:** `snap` (finger-snap burst on every "je claque des doigts"), `pin` (a real logo held in the palm, keyed every .1 s), `pause` (paper pause badge), `cta` (profile card; hide captions from `from` to the end), `capStyles` (cycles 20 caption looks; hide normal captions over it), `camTile` (camera as a gliding framed tile on full paper), `camSplit` (camera panel on top, paper below for an image).
- **A narrated "how it was made" film:** the `md*` beats — `mdGrid`, `mdIntro`, `mdRec`, `mdWave`, `mdCut`, `mdVision`, `mdDiffuse`, `mdCode`, `mdStills`, `mdRender`, `mdAssemble` — full paper, seam 1920, usually inside a `pause`. Each takes `step: {n, of: 5, title, sub, logo}` and `y: 600`.
- **Faceless (no camera):** `paperFlow` first, then `talkHead` or `mascot` (preferred over photo heads), `bgPattern`, `disco`, `dancefloor`, `bills`, `confetti`. Layout `[[0, 1920]]`, `captions.paperY` ~1580.
- **One-off beats:** `crashWall` (car rams a 3D brick wall; use it instead of a crash pose image), `masterCard` (the creator's masterclass card).
- **Story scenes** (`foilHat`, `stampOver`, `cheque`, `crowd`...) are documented in the headers of `engine/lib/scenes-story.js` and `engine/lib/scenes-life.js`. The creator's look avoids `stamp` / `stampOver`: plain text with one blue word.

## Board items

The composable `board` carries most beats. Items: `text`, `chip` (board item, not the standalone `chip` scene), `stamp`, `counter` (also `clock: true` stopwatch), `bar`, `icon`, `logo`, `check`, `label` (slanted thumbnail label), `img` (`frame: 14` for a print border, `imgKeys` swaps content in place), `glass` (frosted panel), `screen` (real UI screenshot with zoom `viewKeys`, `rings`, `arrows` — use it for "la vraie interface"), `edit` (an editing timeline that edits itself), `term` (Claude Code terminal; show the exact skill launched, real Claude logo), `shatter` (a real logo breaks into glass shards — the "X vient de tuer Y" hook), and drawn characters `ostrich`, `starship`, `ferrari`. Any item takes `strikeAt` (with `strikeColor`), and motion via `pop`, `spin`, `dx`, `posKeys`/`scaleKeys`, `morph`, `hold`, `shown`, `slot`. Board `push` keeps a held beat moving; `outDx` whips it out sideways. Item `rot` is in RADIANS (.05 to .1 for a slight tilt; `rot: -4` spins the item half a turn).

Rich items instead of line icons or toggles (the creator calls engine line icons such as hourglass, message, robot or play "infâme", and rejects switches for speed vs quality): `gauge` (speedometer), `pixelate` (image steps from blocks to sharp), `render` (dark render window developing real frames).

## B-roll, actors, hooks, logos

- **Full-screen B-roll** (`spec.broll`) replaces the whole frame for 2 to 5 s over the voice; an **actor card** sits on the paper above the camera with a label, for proof the viewer must read. Find clips with the B-roll database, never by opening files, and read the contact sheet before using one; no good hit means motion design or a generated image, never a random clip. Each entry covers at least the whole sentence it illustrates, starts on the word that names it, and leaves at least 5 s of camera or paper between stretches unless the beat is a montage. After the short: `broll.mjs used <slug> <id ...>`.
- **Actors:** keep card width constant (800) — a card that changes size reads as random. When one card waits alone for its rival, centre it first and move it aside as the rival enters; half an empty stage reads as a bug.
- **Launch hook:** official announcement on top, speaker cut out underneath, from frame 1. Keep the cutout `to` equal to the seam key that leaves 1920 so the hand-off glides instead of dropping him out and back in.
- **App demos:** record at a mobile viewport, never through a desktop UI. Shorts are watched on phones.
- **Real logos, always.** Every named product, tool or app gets its real logo (`assets/logos/<name>.png`), never a letter glyph; glyphs are only for generic ideas. App Store icons first, then the product's GitHub `assets/`, then `apple-touch-icon` / favicon. Check every icon on a contact sheet before using it.

## Adding a scene

Register the scene in `SCENES` in `engine/lib/scenes.js`, add matching sounds in `engine/lib/cues.js`, and name time params with the `At`/`From`/`To` convention. Full contract in `scene-library-special.md`.

## Detail Files

- `~/workspace/custom-skills/short-editing/references/scene-library-spec.md` — every top-level spec key except `captions` (format, cam, layout, cutout, edit/voice keys, music, mix, sfx, grade, fx, vanish, the rejected card/header), plus camera-mode cutout magic backgrounds. Open before authoring or changing any top-level key.
- `~/workspace/custom-skills/short-editing/references/scene-library-captions.md` — the full `captions` key (every style: rise, hard, band, dim, stack hook, straddle, block), caption placement, and the `capStyles` scene. Open before touching captions.
- `~/workspace/custom-skills/short-editing/references/scene-library-media.md` — full-screen B-roll method and rules, actor cards, the launch-tweet hook capture and hand-off, phone-format app-demo recording, and where real logos come from. Open before adding B-roll, an actor, or a logo.
- `~/workspace/custom-skills/short-editing/references/scene-library-board.md` — the `board` scene and every board item, item motion, `push`/`outDx`, and the rich items (`gauge`, `pixelate`, `render`). Open before authoring a board.
- `~/workspace/custom-skills/short-editing/references/scene-library-scenes.md` — parameters for `stat`, `race`, `bars`, `columns`, `recap`, `convo`, `scatter`, `tiles`, `title`, `chat`, `switch`, `tree`, `snap`, `xylo`, `sfxtrack`, `popover`, `overlay`, `pin`, `pause`. Open for the scene being authored.
- `~/workspace/custom-skills/short-editing/references/scene-library-special.md` — the `md*` motion-design film, `pipeline`, `comment`, `tweet`, `article`, audio ceiling, `usage`, `chip`, `cta`, `camTile`, `camSplit`, faceless scenes, the rejected clean layout, adding a scene, `crashWall`, `masterCard`. Open for those scenes or when adding a new one.
