# Script reference

Every script prints the same information with `--help`; `--help` on the script about to run is the cheapest full flag list. This file is the index: the flags every tool shares, the verdict thresholds and platform targets, and one line per tool naming the detail file that holds its full reference. Open the detail file for the tool in hand, not all of them.

## Common flags (summary; full text in `scripts-common.md`)

All scripts accept `--dry-run`, `--json`, `--json-brief` (the same JSON trimmed to `status`, `output`, `dry_run`, `verified`, a compact output-probe `summary`, the tool's own keys and a command count; failures print the full failure document), `--fast`, `--progress`, `--timeout SECONDS`, `--overwrite`, `--plan FILE` (the dry run as a plan `render.py FILE` executes later; `render.py` and `verify.py` refuse it) and `-o OUT` (except `probe`, `check`, `cropdetect`, `scenes`, `batch` and `verify`, which take none). Every tool refuses to replace an existing output without `--overwrite` (`kind: input`, `error.reason: output_exists`, before anything runs); refusals carry `error.reason` and `error.details`, and what a run decided on its own is in `diagnostics: {warnings, fallbacks, skipped}` as well as on stderr.

Every re-encoding tool and `export.py` also take `--hw`/`--no-hw` (VideoToolbox on Apple Silicon, NVENC off macOS for SDR h264/hevc; AV1 stays on the CPU; a job the GPU encoder itself refuses is re-encoded on the CPU and reported in `hw.fallback`/`hw.notes`; `FFMPEG_SKILL_HW=1` makes it the default except for `export.py`; results name the `encoder` that ran). Every editing tool that re-encodes (not `export.py`, whose preset decides) also takes `--codec h264|hevc|av1|prores` (default x264 for SDR, x265 Main10 for HDR; `h264` refuses an HDR source — run `color.py --to-sdr` first; `prores` is 422 HQ and needs `-o NAME.mov` or `.mkv`) and `--quality N` (CRF scale, default 18, 30 for `proxy.py`; ignored by prores). A `render.py` project cannot choose a codec.

`--dry-run` only guarantees nothing is written for writing tools: measuring tools (`probe`, `check`, `sync`, `multicam`, `scenes`, `cropdetect`, `report`, `silence`, `loudness`, `stabilize`, and the measurement inside `metadata --auto-chapters` / `cut --snap beats`) still run their ffmpeg/ffprobe measurements, `render` and `batch` run each stage or step as its own dry run, and `verify` accepts the flag and ignores it (`dry_run: false`).

File-name rules, unusable-input and output-extension refusals, and the one time grammar (`12.5`, `1:30`, `00:01:30.250`, SMPTE `hh:mm:ss:ff` with optional `@fps`; audio bed starts take numeric seconds only) are in `scripts-common.md`. A subtitle or data track a tool cannot carry is dropped and reported as `dropped_non_av_streams: true` in that tool's result.

## Verdict thresholds (what passes)

The numbers behind `verified`, `check.py`'s PASS/WARN/FAIL rows and the cuts the tools make. A
result also carries the tolerance it used in each `verification[]` step (`tolerance`, since 2.18).
Every row names the constant or flag it comes from, and a test holds the table to it
(`test_the_thresholds_table_matches_the_code`).

<!-- thresholds:start -->
| what | value | source | used by |
|---|---|---|---|
| true peak may exceed the dBTP ceiling by | 0.1 dB | `_platforms.TP_TOLERANCE_DB` | `loudness.py`, `check.py`, `export.py` |
| a normalised file is on its `-I` target within | 1.0 LU | `loudness.LUFS_TOLERANCE` | `loudness.py` |
| a levels pass keeps the sound's length to (or one AAC frame, 1024 samples, if longer) | 0.03 s | `loudness.AUDIO_LENGTH_TOLERANCE` | `loudness.py` |
| a joined picture is as long as the clips less the transitions, to (frames) | 1.5 | `join.DURATION_TOLERANCE_FRAMES` | `join.py` |
| ... and at least | 0.05 s | `join.DURATION_TOLERANCE_MIN` | `join.py` |
| the picture and the sound end together, beyond the gap the inputs had, to | 0.25 s | `_common.emit.STREAM_LENGTH_TOLERANCE` | `cut.py`, `join.py`, `export.py` (`stream_lengths`) |
| every kept stream decodes at least one frame in its first and its last | 1.0 s | `_common.emit.DECODE_WINDOW_SECONDS` | `cut.py`, `join.py`, `export.py` (`decode`) |
| a lossless cut may land this far from the asked time before it re-encodes | 0.5 s | `cut.py --tolerance` | `cut.py` |
| silence is sound at or below | -35 dBFS | `silence.py --threshold` | `silence.py` |
| ... lasting at least | 0.6 s | `silence.py --min-silence` | `silence.py` |
| a removed silence is digital silence when 99% of it sits at or below | -90 dBFS | `silence.DIGITAL_SILENCE_DB` | `silence.py` (`silence_kinds`) |
| a cut is flagged when the level around it is within this much of `--threshold` | 10 dB | `silence.CUT_SOUND_MARGIN_DB` | `silence.py` (`cut_warnings`) |
| a track is silent when its peak is at or below | -50 dBFS | `_common.probe.SILENT_PEAK_DBFS` | `check.py`; the `--silence-threshold` default of `join.py`, `audio.py`, `waveform.py` |
| a filler word longer than this is a held vowel, kept | 1.2 s | `_common.decision.FILLER_MAX_WORD` | `silence.py --filler` |
| a pause this long between two tokens of an unspaced script is a word boundary | 0.1 s | `_common.decision.FILLER_BOUNDARY_GAP` | `silence.py --filler` |
| `--content` black: WARN above this share of the duration | 0.10 | `check.BLACK_WARN` | `check.py --content` |
| `--content` black: FAIL at this share | 0.95 | `check.BLACK_FAIL` | `check.py --content` |
| `--content` black: a pixel is black below this share of the luma range | 0.10 | `_common.probe.CONTENT_BLACK_PIX_TH` | `check.py --content` |
| `--content` black: a black run shorter than this is not counted | 0.1 s | `_common.probe.CONTENT_MIN_SPAN` | `check.py --content` |
| `--content` frozen: WARN when the longest span is above this, or above 30% | 3.0 s | `check.FROZEN_WARN_S` | `check.py --content` |
| `--content` frozen: FAIL when one span covers this share | 0.95 | `check.FROZEN_FAIL` | `check.py --content` |
| `--content` frozen: a picture unchanged for at least this long is frozen | 0.5 s | `_common.probe.CONTENT_FREEZE_MIN` | `check.py --content` |
| `--content` frozen: frames this close count as unchanged (freezedetect noise) | -60 dB | `_common.probe.CONTENT_FREEZE_NOISE` | `check.py --content` |
| `--content` silence: WARN above this share below the silent level | 0.50 | `check.SILENCE_WARN` | `check.py --content` |
| `--content` silence: FAIL at this share | 0.95 | `check.SILENCE_FAIL` | `check.py --content` |
| `--content` silence: a silent run shorter than this is not counted | 0.5 s | `_common.probe.CONTENT_SILENCE_MIN` | `check.py --content` |
| `--content` dropout: a gap of sound at or below | -80 dBFS | `_common.probe.CONTENT_DROPOUT_DB` | `check.py --content` |
| ... between (s) and 1 s long, with sound on both sides | 0.02 s | `_common.probe.CONTENT_DROPOUT_MIN` | `check.py --content` |
| `--levels`: FAIL when one frame has more than this share of its luma (or of its chroma) samples out of the legal range | 1.0 % | `check.py --levels-tolerance` | `check.py --levels` |
| `--legalize`: the written file may keep this share of one frame's luma (or chroma) samples out of range (step `legal_levels`) | 1.0 % | `color.LEGALIZE_TOLERANCE_PCT` | `color.py --legalize` |
| a beat grid below this confidence is not snapped to | 0.5 | `_common.decision.BEAT_MIN_CONFIDENCE` | `cut.py --snap beats`, `scenes.py --beats` |
<!-- thresholds:end -->

Delivery targets per platform (`scripts/_platforms.py`). A file passes loudness within the
platform's tolerance of its target, and true peak at or below its ceiling plus 0.1 dB. The
maximum length (and the file size `check.py` reads from the same table) is an upload limit: the
table's as of `_platforms.UPLOAD_LIMITS_AS_OF`, guidance rather than a requirement, because
platforms change it and whoever uploads checks the current one. `check.py` WARNs over it;
`export.py` trims to it unless `--allow-long` and holds the written length to it with no tolerance.

<!-- platforms:start -->
| platform | loudness | tolerance | true peak | max duration |
|---|---|---|---|---|
| `tiktok` | -14 LUFS | ±2 LU | -1 dBTP | 600 s |
| `reels` | -14 LUFS | ±2 LU | -1 dBTP | 90 s |
| `shorts` | -14 LUFS | ±2 LU | -1 dBTP | 180 s |
| `youtube` | -14 LUFS | ±2 LU | -1 dBTP | 43200 s |
| `youtube-hdr` | -14 LUFS | ±2 LU | -1 dBTP | 43200 s |
| `youtube-av1` | -14 LUFS | ±2 LU | -1 dBTP | 43200 s |
| `x` | -14 LUFS | ±3 LU | -1 dBTP | 140 s |
| `linkedin` | -14 LUFS | ±3 LU | -1 dBTP | 600 s |
| `facebook` | -14 LUFS | ±3 LU | -1 dBTP | 14400 s |
| `podcast` | -16 LUFS | ±1 LU | -1 dBTP | — |
| `broadcast` | -23 LUFS | ±1 LU | -1 dBTP | — |
| `custom` | — | ±2 LU | -1 dBTP | — |
<!-- platforms:end -->

## Tools

Cut, fit and inspect (`scripts-cut-fit.md`):
- `probe.py` — inspect streams, HDR format, keyframes near a time.
- `cut.py` — cut/join segments; stream copy by default, `--accurate`, `--smart`, `--remove`, word-timed cuts, `--snap beats`, `--audition`.
- `fit.py` — target duration and/or aspect, exact box (`--rect`), rotate/flip, fps, crop path, timed zoom.
- `crop.py` — alias of `fit.py --rect` for a known rectangle.
- `cropdetect.py` — measure black bars and motion centre; writes nothing.

Picture (`scripts-picture.md`):
- `deinterlace.py` — yadif, frame or field rate. `denoise.py` — hqdn3d picture noise.
- `redact.py` — blur, pixelate or delogo a known rectangle. `sphere.py` — flat viewport from 360 video.
- `straighten.py` — rotate by a small angle, crop or pad the gaps.
- `insert.py` — still image to a timed silent clip, Ken Burns zoom/pan.
- `background.py` — solid/gradient clip, or a transparent alpha canvas.
- `reverse.py` — reverse playback (buffers the clip). `stabilize.py` — vidstab two-pass.
- `sequence.py` — numbered/globbed stills to video. `freeze.py` — hold a frame.
- `pad.py` — black/silent seconds at the start/end. `speedramp.py` — per-segment speeds.
- `loop.py` — repeat, seamless crossfade or boomerang. `broll.py` — cut away and come back.
- `grid.py` — tile clips into a labelled grid.

Edit (`scripts-edit.md`):
- `metadata.py` — chapters (file or `--auto-chapters`) and tags, streams copied.
- `silence.py` — remove dead air and filler words; sentence-aware pauses, timemap, audition clips.
- `join.py` — concatenate; plain cut by default, named transitions, `--copy`, J/L audio cuts, `--list`.

Whole edit and destinations (`scripts-render.md`):
- `render.py` — the whole edit in one project.json: stages, plans, cache, preview, timeline export, compare-project. A project transition defaults to a 0.5 s fade, unlike `join.py`'s plain-cut default.
- Delivery templates — `render.py --template tiktok|reels|shorts|youtube|x|linkedin|facebook|podcast|audiogram|all`, one command per destination.

Measure and check (`scripts-analysis.md`):
- `scenes.py` — scene changes, highlights, beat grid, shots/audio-peaks/speech, `--find` a spoken phrase.
- `check.py` — pre-delivery PASS/WARN/FAIL per platform, plus `--content`, `--levels` and `--compare` change-scope checks. Run it as the final step before reporting a deliverable.

Captions (`scripts-caption.md`):
- `caption.py` — burn or mux subtitles: wrapping, fit-size, animate/karaoke, emoji, fonts by script, multi-language tracks; `--transcribe` for local speech-to-text (Parakeet/Whisper, never uploaded).

Graphics and layers (`scripts-graphics-overlay.md`):
- `graphics.py` — lower-third/title/chapter/progress/countdown/bug/sticker/hook/meme templates, alpha layers.
- `brand.json` — one file for fonts, colours, logo, margins, caption look.
- `overlay.py` — logo, image, title text, video picture-in-picture, chroma key, placed pieces.
- MCP server — `python3 mcp/server.py` for other hosts; inside this skill call the scripts directly.

Sync and colour (`scripts-sync-color.md`):
- `sync.py` — offset detection, alignment, drift correction, one or many sources.
- `color.py` — HDR to SDR, LUTs, typed correction, legalize, retag, strip Dolby Vision.

Sound (`scripts-audio.md`):
- `audio.py` — voice clean-up, denoise, music/effects beds, ducking, pan, EQ, gain envelope, limiter, multi-track output.
- `loudness.py` — EBU R128 two-pass normalisation, per-target versions, band/stereo-width measurement.
- `waveform.py` — waveform/spectrum video, audiograms, cut-review PNGs at given times.

Batch and delivery (`scripts-batch-delivery.md`):
- `batch.py` — same recipe over a folder, cached, parallel jobs, watch mode.
- `multicam.py` — align cameras and switch. `verify.py` — run the toolchain on the user's own footage first.
- `look.py` — contact sheets and frames to judge.
- `export.py` — delivery presets (platform, ProRes/DNxHR, alpha, key/fill, gif, copy/repair); platform presets normalise loudness by default.
- `proxy.py` — low-bitrate proxy for analysis/preview. `report.py` — self-contained HTML delivery report.

## Detail Files

- `references/scripts-common.md` — common flags in full (`--json-brief`, `--hw`, `--codec`/`--quality`, refusals, diagnostics, dry-run semantics), file names and unusable inputs, time grammar. Open when a flag's exact behaviour or a refusal reason matters. Read it with `muse.read`.
- `references/scripts-cut-fit.md` — probe, cut, fit, crop, cropdetect in full. Open before cutting, reframing or measuring bars. Read it with `muse.read`.
- `references/scripts-picture.md` — deinterlace, denoise, redact, sphere, straighten, insert, background, reverse, stabilize, sequence, freeze, pad, speedramp, loop, broll, grid. Open for any of those tools. Read it with `muse.read`.
- `references/scripts-edit.md` — metadata, silence, join in full. Open for chapters/tags, dead-air or filler removal, concatenation. Read it with `muse.read`.
- `references/scripts-render.md` — render.py project format, plans, cache, timeline export, compare-project, delivery templates and their frame/safe-zone table. Open for any multi-step edit or template delivery. Read it with `muse.read`.
- `references/scripts-analysis.md` — scenes and check in full. Open for scene/beat/highlight measurement or pre-delivery compliance. Read it with `muse.read`.
- `references/scripts-caption.md` — caption.py and transcription in full. Open for subtitles, karaoke, emoji, fonts, or speech-to-text. Read it with `muse.read`.
- `references/scripts-graphics-overlay.md` — graphics templates, brand.json, overlay layers, MCP server. Open for titles, logos, PiP or chroma key. Read it with `muse.read`.
- `references/scripts-sync-color.md` — sync and color in full. Open for alignment/drift or HDR/LUT/colour work. Read it with `muse.read`.
- `references/scripts-audio.md` — audio, loudness, waveform/audiogram in full. Open for sound clean-up, beds, ducking, EQ, or loudness targets. Read it with `muse.read`.
- `references/scripts-batch-delivery.md` — batch, multicam, verify, look, export, proxy, report in full. Open for folder recipes, delivery presets, or checking a result visually. Read it with `muse.read`.
