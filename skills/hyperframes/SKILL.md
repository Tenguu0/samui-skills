---
name: hyperframes
description: Render video from HTML with HyperFrames (HeyGen, open-source, Remotion-like) and composite gta-components GTA overlays onto vertical 1080x1920 clips. Read first before any HyperFrames install, render, or GTA-clip upgrade.
---

# HyperFrames — HTML-to-Video + GTA Overlays

HyperFrames renders plain HTML compositions to video by seeking a paused
GSAP timeline frame by frame in headless Chrome and encoding with FFmpeg.
Compositions are HTML files with timing attributes; overlays are rendered
transparent (WebM) and composited over real footage with ffmpeg.

## When to use

- Upgrade a GTA VI vertical clip with an animated title sting, handle
  watermark, HUD, captions, or other GTA-style graphics.
- Any new video built from HTML instead of a timeline editor.
- Do NOT use when a plain ffmpeg cut/composite already does the job —
  HyperFrames local renders on this VM are SLOW (see "Render speed").

## Prerequisites (verified 2026-11-23)

- Node.js v24.22.1, npm 10.9.4, FFmpeg 8.1.2 — all present on this VM.
- Chrome Headless Shell (downloaded by `browser ensure`, ~150 MB).
- Disk: 126 GB free on /home; **/tmp is only a 512 MB tmpfs** — never let
  renders use /tmp (see "Render command").
- RAM: 7.7 GB total, ~0.8–1.6 GB available — HyperFrames auto-engages
  low-memory mode (1 worker, screenshot capture). Do NOT run ffmpeg
  encodes in parallel with a render; the render will time out.

## Install

Official skills (6: hyperframes, hyperframes-cli, hyperframes-registry,
media-use, reverse-any-video, style-sampling) live at
`~/.agents/skills/hyperframes/` (also `~/.claude/skills/`). Install/update:

```bash
cd ~/workspace/hyperframes-setup
npx --yes hyperframes skills update
```

- The FIRST attempt via `npx skills add heygen-com/hyperframes` opens an
  interactive picker and hangs — use `skills update` instead.
- **PITFALL — npx launcher mangles commands:** `npx hyperframes doctor
  --json` and `npx hyperframes help render` fail with `Unknown command:`.
  Run the CLI through the skill's wrapper script instead (same args):
  `node ~/.agents/skills/hyperframes/scripts/plugin-cli.mjs <command>`
- **PITFALL — /tmp full:** the skills installer clones into /tmp; a stale
  403 MB `/tmp/skills-*` dir from a failed run fills the 512 MB tmpfs and
  the next install fails with `No space left on device`. Delete stale
  `/tmp/skills-*` dirs before retrying.
- Read the installed skill before rendering:
  `~/.agents/skills/hyperframes/SKILL.md` (contract) and
  `~/.agents/skills/hyperframes-cli/SKILL.md` (commands).
  Vertical clips: `~/.agents/skills/hyperframes/references/types/vertical.md`
  (safe zone 288–1248 px vertical, 120–888 px horizontal on 1080x1920;
  frame 0 is the thumbnail/hook; captions inside the 80% title-safe box).

## Doctor / browser

```bash
cd <project-dir>
node ~/.agents/skills/hyperframes/scripts/plugin-cli.mjs doctor --json
node ~/.agents/skills/hyperframes/scripts/plugin-cli.mjs browser ensure
```

- `browser ensure` REFUSES a group-writable `~/.cache` or `~`:
  `chmod go-w ~/.cache ~` (tool's own fix; home was `drwxrws---`).
- Doctor on this VM: Version 0.9.85 OK, Node OK, FFmpeg OK, Chrome
  downloaded OK; Memory FAIL (low), Frames-cache FAIL (/tmp), whisper/TTS/
  BGM/Docker not installed (optional, not needed).

## Composition contract (essentials)

- Root: `index.html`, `data-composition-id`, `data-duration` (video length),
  `data-width` / `data-height` (e.g. 1080x1920), `data-fps` (else 30).
- Every timed element: `class="clip"`, `data-start`, `data-duration`
  (seconds). Paint order is `z-index`; `data-track-index` is only a
  Studio lane.
- One paused GSAP timeline, registered as
  `window.__timelines["<data-composition-id>"] = tl`.
- No `Date.now()`, unseeded `Math.random()`, timers, `repeat: -1`, network
  fetches. No tweening `display`/`visibility`/`autoAlpha` on `.clip`.
- `<video>` keeps sound only with `data-has-audio="true"`, else muted.
- Asset paths are `assets/...` relative, no leading `/`.
- Check before render: `... plugin-cli.mjs lint` and `check --json`.
  Fix every error; weigh warnings.

## GTA components (gta-components repo)

Source: https://github.com/echris6/gta-components (MIT code, fonts SIL OFL,
NOT affiliated with Rockstar, footage NOT included). 126 components:
76 long-form (each with 16:9 + 9:16 versions) + 50 Shorts-only 9:16.
Local copy: `~/workspace/hyperframes-setup/gta-components-main/`
(tarball via codeload, never `git clone` — clone fires a security notice).

- Long-form pins `hyperframes@0.9.72`; Shorts-only pin `0.8.162`.
  The installed CLI is 0.9.85 and renders the Shorts copies fine.
- Each component is a HyperFrames project (one `index.html` + CSS + GSAP).
  Variables via `data-composition-variables` (JSON in the `<html>` tag).
- `./setup.sh <component-dir>` copies shared fonts + kit into the
  component's `assets/` and creates empty footage folders.
- **Overlay mode:** render with `--variables '{"bg":"none"}'
  --format webm` for a transparent file to composite over own footage.
  Own clips go in `assets/shots/`.
- Useful Shorts components: `05-hook-title` (hook title sting, 5.36 s),
  `06-handle-watermark` (handle watermark, 6.75 s), `03-word-captions`,
  `08-title-sting`, `48-mission-hud`, `49-status-banner`,
  `10-mission-passed`, `08-wanted-level`, `44-minimap`.
- Customise by editing the `CONFIG` block at the top of the component's
  `<script>` (e.g. hook-title `line1`/`keyword`; watermark `handle`).

### PITFALL — missing plate footage fails the render

Components reference sample footage in `assets/shots/*.mp4` (e.g.
hook-title: `v51-gp-police-desert-v.mp4`, `v52-gp-police-bridge-v.mp4`,
`v30-street-explosion-v.mp4`, `v44-bridge-skyline-v.mp4`). `setup.sh`
leaves those folders EMPTY. Lint only warns (`missing_local_asset`),
but the render FAILS HARD at video extraction
(`VIDEO_SOURCE_UNRENDERABLE`, `source_missing=4`).
Fix: put a valid video at each referenced path — 2 s trims of the
clip's own footage work (the `bg:"none"` script hides them anyway,
and the plate stays usable if `bg:"plate"` is ever wanted):

```bash
ffmpeg -y -v error -ss 0 -i <clip.mp4> -t 2 -c copy \
  <project>/assets/shots/v51-gp-police-desert-v.mp4
```

### PITFALL — CDN scripts are blocked inside headless Chrome

Components load GSAP + Three.js from jsdelivr. The VM's curl reaches
jsdelivr fine, but headless Chrome fails with
`net::ERR_TUNNEL_CONNECTION_FAILED` (`SUB_TIMELINE_SCRIPT_FAILURE`,
`THREE is not defined`). Fix: vendor the libs locally and rewrite the
`<script src>` tags (done for the canary copies):

```bash
curl -sL -o shared-vendor/three-0.160.0.min.js \
  https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js
curl -sL -o shared-vendor/gsap-3.14.2.min.js \
  https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js
cp shared-vendor/*.js <project>/assets/vendor/
# in index.html: replace the two jsdelivr URLs with
# assets/vendor/gsap-3.14.2.min.js and assets/vendor/three-0.160.0.min.js
```

## Render command

```bash
cd <project-dir>
export TMPDIR=~/workspace/hyperframes-setup/tmp
node ~/.agents/skills/hyperframes/scripts/plugin-cli.mjs render . \
  --variables '{"bg":"none"}' --format webm --frames-cache-dir off \
  -o <out.webm>
```

- **PITFALL — /tmp disk check:** without `TMPDIR` redirected, render
  refuses with `Low disk space — 0.5 GB free at /tmp`. Always export
  `TMPDIR` to a workspace dir and pass `--frames-cache-dir off`
  (or a workspace path).
- **PITFALL — timeout kills the render:** a 5.36 s overlay takes many
  minutes (see speed). NEVER wrap the render in `timeout 280` — the
  SIGTERM cancels it (`render_cancelled_by_sigterm`). Run it as a
  background exec with output to a log file and poll the log.
- **PITFALL — external SIGTERM:** a render can also be killed by the
  runtime itself (hit 2026-11-23: tomorrow's hook-title render died at
  frame 109/161 after ~21 min, exitSignal 15, no timeout on my side).
  Captured frames are streamed, NOT saved — the `work-*/captured-frames`
  dir stays empty, so a killed render is unrecoverable and must be
  restarted from frame 0. Budget for a possible restart.
- **PITFALL — home perms revert after a service restart:** the runtime
  resets `/home/hatch` to group-writable (`drwxrws---`), and then
  `browser ensure` / render refuse Chrome with "can be changed by
  another user account". Before every render session, check
  `ls -ld ~` and re-apply `chmod go-w ~` if needed (hit 2026-11-23:
  perms reverted at ~14:21 UTC and broke a render relaunch).
- `render --quality looks` is the default (CRF 16); `draft` while
  iterating, `delivery` for final. `render --help` via plugin-cli
  lists all flags (`--fps`, `--workers`, `--resolution`, `--debug`).
- Progress: `grep "Streaming frame" <log>`; log also carries
  `@hf-diagnostic` JSON on failure.

### Render speed (this VM, measured 2026-11-23)

- Low-memory mode auto-on (<= 8 GB RAM): 1 worker, screenshot capture.
- hook-title (5.36 s, 161 frames, Three.js 3D keyword + bloom, software
  WebGL): **61 min** (~20 s/frame; `GPU stall due to ReadPixels` warning
  is normal on the slow path).
- watermark (6.75 s, 203 frames, small 3D coin): **16 min** (~5 s/frame).
- A 45 s 1080x1920 60 fps ffmpeg composite (colorkey + 2 overlays):
  ~3.5 min alone, ~9 min while a render runs — never encode in parallel
  with a render.
- Do NOT raise `--workers` here: only ~0.8 GB RAM is free during a
  render; extra Chrome workers (~256 MB each) risk OOM.
- A concurrent ffmpeg encode starves the render's Chrome and trips the
  45 s `window.__hf` readiness timeout
  (`CAPTURE_TRANSIENT_BROWSER`). Run renders alone.

## Verify a render

```bash
ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=codec_name,width,height,r_frame_rate \
  -of default=noprint_wrappers=1 <out.webm>
# frames at start / middle / end; check the overlay is visible,
# text is not cut off, transparency is real (checkerboard behind)
ffmpeg -y -v error -ss 1 -i <out.webm> -frames:v 1 /tmp/check-1.png
```

Per the clip skills: also `npx hyperframes snapshot` to see frames
before replying, and `check --json` after the last edit.

## Composite overlay over base footage (ffmpeg)

**Transparency on this VM is BROKEN at the WebM level — read this first.**
A render with `--variables '{"bg":"none"}' --format webm` reports
`needsAlpha: true` at compile, but the file comes out `pix_fmt=yuv420p`
(NO alpha channel). An `overlay` filter therefore treats it as an opaque
black rectangle that covers the footage. Do NOT use plain `overlay`.
`blend=all_mode=screen` is also WRONG: it turns the whole frame magenta
(verified in both YUV and RGB — the overlay's near-black background
carries a tint that screen amplifies, and it bleaches the gold keyword
to near-white). The working method is **colorkey** (verified 2026-11-23):

```bash
ffmpeg -y -i <base-1080x1920.mp4> -i <overlay1.webm> -i <overlay2.webm> \
  -filter_complex \
  "[1:v]colorkey=0x000000:0.05:0.1[ov1]; \
   [2:v]colorkey=0x000000:0.05:0.1[ov2]; \
   [0:v][ov1]overlay=0:0:enable='between(t,0,5.36)':eof_action=pass[v1]; \
   [v1][ov2]overlay=0:0:enable='between(t,0,6.75)':eof_action=pass,format=yuv420p[v]" \
  -map "[v]" -map 0:a -c:v libx264 -preset medium -crf 23 \
  -c:a aac -b:a 128k -movflags +faststart <out.mp4>
```

- `colorkey=0x000000:0.05:0.1` keys out the black background; the dark
  ink edge (#07080B) survives, the gold keyword keeps its colour, and the
  footage colours stay natural. A faint gold fringe can remain on the
  keyword's top edge (the bloom edge) — looks intentional.
- `eof_action=pass` is REQUIRED on every overlay: the default `repeat`
  freezes the overlay's last frame over the rest of the video.
- `enable='between(t,0,<duration>)'` confines each overlay to its sting
  (hook-title 5.36 s, watermark 6.75 s); after both end, base passes clean.
- Verify the composite with ffprobe (duration/resolution) + read frames
  at ~1 s / 3 s / 6 s: title legible, nothing cut off, base video intact.
- Untested alternative for true alpha: `--format mov` (ProRes 4444) or
  `--format png-sequence` (RGBA frames) — each costs a full re-render
  (~60 min for a 3D title), so try only if colorkey ever fails.

## Canary (Windah #13) — VERIFIED 2026-11-23

- Base: `~/workspace/instagram-shorts/gta6-windah-13.mp4` (45 s, Jason
  shirtless painting, 1080x1920, 60 fps).
- Overlays (canary copies in
  `~/workspace/hyperframes-setup/windah13-canary/`):
  `hook-title/` — CONFIG `line1: "SHIRTLESS JASON"`, `keyword: "PAINTS"`;
  `watermark/` — CONFIG `handle: "@tenguu_0"`, avatar replaced with
  `~/workspace/instagram-shorts/gta6-profile-pic-v3.jpg` (1080x1080).
- Renders: `hook-title.webm` (VP9, 1080x1920, 30 fps, 5.366 s, 1.6 MB,
  61 min) + `watermark.webm` (VP9, 1080x1920, 30 fps, 6.766 s, 555 KB,
  16 min). Both `pix_fmt=yuv420p` — no alpha (see Composite section).
- Output: `~/workspace/instagram-shorts/gta6-windah-13-hyperframes.mp4`
  (h264, 1080x1920, 60 fps, 45.0 s, 18.5 MB, AAC audio).
  VERIFIED by frames: 1 s title gold + watermark typing in, 3 s title +
  watermark + gold coin, 6 s title gone / watermark remains, 10 s clean
  base footage (no frozen overlay). Colours natural, text crisp.
  (do NOT overwrite the v1, do NOT post).
- Work files: `~/workspace/hyperframes-setup/windah13-canary/
  {hook-title.webm, watermark.webm, *-render.log, shared-vendor/}`.

## Tomorrow's clip (24 Nov) — VERIFIED 2026-11-23

- Source: PressStartPlay Part 2, 49:00–50:00 (60 s, poolside sunset
  dialogue: Brian "Them was the days we had, didn't we?", Jason on
  flamingo float "Can't you just play dumb?", woman "What the hell,
  Cal?"). Theme: epik. Base cut:
  `~/workspace/hyperframes-setup/clip05-epik-kolam-base.mp4`
  (1080x1920, 60 fps, 60.0 s, 21 MB; crop 608x1080 centre + lanczos
  to 1080x1920, libx264 medium crf 23, aac 128k, +faststart).
- Overlays (`~/workspace/hyperframes-setup/clip05-canary/`): hook-title
  CONFIG `line1: "GOLDEN HOUR"`, `keyword: "LEONIDA"` (render 29.5 min)
  + watermark `@tenguu_0` (render 6.2 min). Same plate/vendor fixes as
  the canary (plate trims from the pool footage).
- Output: `~/workspace/instagram-shorts/
  gta6-clip-05-epik-kolam-hyperframes.mp4` (h264, 1080x1920, 60 fps,
  60.0 s, 21.9 MB, AAC audio). VERIFIED by frames: 1 s title gold +
  watermark typing in over Brian, 3 s title + watermark + gold coin
  over Jason on the flamingo, 6 s title gone / watermark remains,
  10 s clean base footage. Cover
  `gta6-clip-05-epik-kolam-cover.jpg`, caption
  `gta6-clip-05-epik-kolam-caption.md`, row added to
  `~/workspace/instagram-shorts/clips-sources.md` (klip 05).
  NOT posted — Zulfan posts it himself.
- Pipeline rules live in `~/workspace/custom-skills/gta6-clip-studio/
  SKILL.md` (read it first); rendering in
  `~/workspace/custom-skills/ffmpeg-export/SKILL.md`; motion in
  `~/workspace/custom-skills/motion-design-skill/SKILL.md`; subtitles in
  `~/workspace/custom-skills/clip-subtitles/SKILL.md`; composition model
  in `~/workspace/custom-skills/remotion-video/SKILL.md`.

## Skills read for this setup (2026-11-23)

- `~/workspace/custom-skills/gta6-clip-studio/SKILL.md` (pipeline)
- `~/workspace/custom-skills/remotion-video/SKILL.md` (composition model)
- `~/workspace/custom-skills/ffmpeg-export/SKILL.md` (render/export)
- `~/workspace/custom-skills/motion-design-skill/SKILL.md` (motion)
- `~/workspace/custom-skills/clip-subtitles/SKILL.md` (subtitles)
- `~/.agents/skills/hyperframes/SKILL.md` + `references/types/vertical.md`
- `~/.agents/skills/hyperframes-cli/SKILL.md`
- gta-components README + `components.json` + `05-hook-title` /
  `06-handle-watermark` sources
