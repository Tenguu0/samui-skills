# Script reference — picture tools

Detail file for `scripts.md`. Open for deinterlace, denoise, redact, sphere, straighten, insert, background, reverse, stabilize, sequence, freeze, pad, speedramp, loop, broll and grid. Common flags, file-name rules and the time grammar are in `scripts-common.md`; `--help` on the script about to run is the full flag list.

## deinterlace.py — deinterlace interlaced footage
```
deinterlace.py INPUT [--mode frame|field] [--parity auto|tff|bff] [--only-interlaced] [-o OUT]
```
Wraps FFmpeg's `yadif` filter. `--mode frame` (default) keeps the source
frame rate; `--mode field` emits one frame per field, doubling the output
frame rate. `--parity` overrides field order when the container gets it
wrong; `--only-interlaced` skips frames the source doesn't itself mark
interlaced. Does not detect whether the source needs deinterlacing --
that's a `look.py` judgement call (visible combing on motion).

## denoise.py — reduce video noise/grain
```
denoise.py INPUT [--strength low|medium|high] [--luma-spatial F] [--chroma-spatial F]
                  [--luma-temporal F] [--chroma-temporal F] [-o OUT]
```
Wraps FFmpeg's `hqdn3d` filter. `--strength` picks a tested preset scaling
all four of hqdn3d's spatial/temporal luma/chroma parameters together; the
four `--luma-*`/`--chroma-*` flags override any of them individually.
Heavier denoising trades fine detail for a cleaner but softer image -- for
audio noise reduction use `audio.py --denoise` instead, this tool only
touches the picture.

## redact.py — blur, pixelate, or interpolate away an exact rectangle
```
redact.py INPUT --x X --y Y --width W --height H [--mode blur|pixelate|delogo]
                 [--blur-strength N] [--block-size N] [-o OUT]
```
Same rectangle convention as `crop.py` -- the rectangle must already be
known (a saved detection box, a hand-picked region); this tool does not
locate faces, plates, logos or burned-in text itself. `--mode blur`
(default) box-blurs the rectangle; `--mode pixelate` mosaics it into
`--block-size`-px blocks, the more unmistakably-redacted look often wanted
for compliance footage. `--mode delogo` runs ffmpeg's `delogo` filter,
which fills the rectangle from the picture around it: a fixed logo or a
burned-in line that does not move. That is a border blend, not inpainting,
and a logo that travels or subtitles that change position are out of
scope. The filter reads a 1 px ring outside the box, so the box cannot
touch the frame edge, and it only interpolates 8-bit YUV (an HDR or 10-bit
source is refused; `color.py --to-sdr` first). Blur and pixelate cover the
rectangle exactly at an odd `--x`/`--y` too (on 4:2:0 the chroma sample on an
odd edge is shared with the pixel outside). The rest of the frame, and
the whole clip's timeline, are untouched -- to cover only part of the
timeline, `cut.py` the clip into segments first.

## sphere.py — flat viewport extraction from 360/spherical video
```
sphere.py INPUT [--input-projection equirect|fisheye|dfisheye|c3x2|c6x1|barrel|cylindrical|hequirect]
                 [--yaw D] [--pitch D] [--roll D] [--h-fov D] [--v-fov D]
                 [--width W] [--height H] [--interp METHOD] [--stereo mono|sbs|tb]
                 [--audio-stream N] [-o OUT]
```
Wraps FFmpeg's `v360` filter to bake out an ordinary flat clip pointed at a
fixed direction — the same "look this way" operation a VR headset or a 360
player's viewport does. `--yaw`/`--pitch`/`--roll` aim the camera (each
-180..180, default 0); `--h-fov`/`--v-fov` set how wide the view is (each
1..170; `--h-fov` defaults to 90, and without `--v-fov` the vertical view is the
one that keeps the output's pixels square, 58.7 at 90 and 1920x1080; a pair that
is not square-pixel is drawn as given and said in `notes`). `--input-projection` must match the source's own
projection (default `equirect`, the most common capture/export format) —
this tool cannot detect it from the pixels, so a wrong value produces a
distorted or garbled output, not an error. There is no subject detection or
tracking here: only the typed aim you give it. For a shot that follows a
moving subject, call this once per keyframe viewpoint from outside this
tool. `--width`/`--height` must be even (4:2:0 chroma); default 1920x1080.

## straighten.py — rotate by an arbitrary angle (horizon correction)
```
straighten.py INPUT --degrees D [--fit crop|pad] [--fill-color C] [-o OUT]
```
Distinct from `fit.py --rotate`, which only turns the picture in exact
90-degree steps -- this wraps FFmpeg's `rotate` filter for a small
corrective tilt (`--degrees`, -45..45). Rotating by a non-90-degree angle
leaves triangular gaps at the corners: `--fit crop` (default) scales up
just enough to fill the frame with no visible gap, losing a thin border of
the original picture; `--fit pad` keeps the full original picture and fills
the gaps with `--fill-color`. Does not measure the tilt itself -- give the
degrees once you can see how far off it is (a `look.py` judgement call).

## insert.py — still image to a timed silent clip
```
insert.py IMAGE --duration T [--width W] [--height H] [--fps N]
                 [--zoom in|out [--zoom-amount 1.3]] [--pan left|right|up|down] [-o OUT]
```
Produces a silent, exact-duration clip from one image. `--width`/`--height`
resolve like `fit.py`'s (one given -> the other follows the image's aspect;
both given -> exact frame, scaled to fill and centre-cropped, never
distorted). `--zoom in|out` is a Ken Burns effect: a slow linear zoom across
the whole clip, ending (zoom in) or starting (zoom out) at `--zoom-amount`
(default 1.3). `--pan` drifts the visible window across the image while
zoomed — it needs `--zoom` (panning uses the extra image area a zoom exposes).

## background.py — generate a solid-colour or gradient clip
```
background.py -o OUT --duration T --width W --height H
              [--color C | --gradient C1:C2 [--angle DEG]]
background.py -o OUT.mov --duration T --width W --height H --transparent
              [--alpha-codec prores4444|qtrle|png|vp9] [--alpha-mode straight|premultiplied]
```
No input file: ffmpeg's own `color`/`gradients` source filters generate the
clip directly. For a title-card background, a placeholder layer, or a base
for `overlay.py` to composite onto. `--width`/`--height` must be even.
`--angle DEG` (any value, 0 = left to right, 90 = top to bottom) runs the gradient from the corner
the direction starts from (C1) to the opposite one (C2).
`--transparent` writes a canvas with alpha 0 in every pixel in an alpha line:
ProRes 4444 with 16-bit alpha (default; `.mov`/`.mkv`), `qtrle` (`.mov`), `png`
(`.mov`/`.mkv`) or `vp9` (`.webm`/`.mkv`). It is the base layer
`graphics.py --keep-alpha` and `overlay.py --keep-alpha` draw one element on, for
a per-element layer with transparency. Every written frame's alpha is read back
(`alpha` step, expected 0); `--color`/`--gradient` do not apply.

## reverse.py — reverse playback
```
reverse.py INPUT [--no-audio] [-o OUT]
```
Reverses video (and audio, unless `--no-audio`) with ffmpeg's `reverse`/
`areverse` filters, which buffer the whole clip in memory — keep this to
clips it makes sense to reverse (seconds to a couple of minutes), not
something this tool limits for you. A `memory_heavy` warning says when the
decoded frames come to more than about 2 GiB (size, chroma, depth and frame
count, not the length alone).

## stabilize.py — motion stabilisation
```
stabilize.py INPUT [--shakiness 1-10] [--smoothing N] [--zoom 0-100] [-o OUT]
```
Two-pass `vidstabdetect`/`vidstabtransform`: pass 1 analyses camera motion to
a temporary transforms file (deleted after the run), pass 2 smooths and
re-renders. `--shakiness` (default 5) trades analysis time for how much
motion it looks for; `--smoothing` (default 15) is how many neighbouring
frames the camera path is averaged over; `--zoom` crops in slightly to hide
the black edges stabilizing can introduce, and is the only zoom applied (0, the
default, keeps the original framing and lets the edges show: vidstab's own
"optimal zoom" is off). Needs an ffmpeg built with
`--enable-libvidstab`; `doctor` reports this tool `usable: no` when that's
missing (a plain Homebrew ffmpeg build, for example) rather than failing at
run time. The frames keep their times, so the source's subtitle track is kept
as `crop.py` keeps it (`dropped_non_av_streams` says when it could not be).
vid.stab aborts on an RGB picture, so an RGB source (a PNG, a qtrle or
PNG-in-MOV clip) is stabilized as a YUV 4:4:4 copy (converted to BT.709 as every SDR RGB
re-encode is, or, for an HDR or BT.2020 RGB source, with the matrix its 10-bit line tags;
FFmpeg's own conversion for an SDR source on a `--codec prores` line), with a note; the
output's pixel format is the encoder line's (`probe.video.pix_fmt`).

## sequence.py — numbered/globbed image sequence to video
```
sequence.py --dir DIR --pattern "frame_%04d.png"|"*.png" --fps N
            [--start-number N] [--width W] [--height H] [-o OUT]
```
Turns a numbered or glob-matched set of still images into a video. Glob
matches are ordered naturally (`img2` before `img10`). The match
is checked on disk before ffmpeg runs (an empty match or a missing first
frame is refused here, not discovered from an opaque ffmpeg error), and every
frame is decoded once (ffprobe) before the encode. When that check completes, a
frame that is not an image it can decode (a text file named `.png`, a truncated
PNG) is refused, `kind: input`, `reason: still_unreadable`, with the frames
named. When ffprobe fails on the frame list or reads back no frame, the frames
are not checked: a note says so and the encode runs.

## freeze.py — hold a frame for N seconds
```
freeze.py INPUT --hold T [--at T] [--mode insert|extend] [-o OUT]
```
`--at` (default: the last frame) is the timestamp to freeze; `--hold` is
how long the freeze lasts. `--mode insert` (default) inserts the hold at
`--at`, pushing everything after it later by `--hold` seconds. `--mode
extend` only works with `--at` at (or past) the clip's end and just makes
the last frame last `--hold` seconds longer, with nothing pushed; `--mode insert` at
the clip's end (no `--at`) does the same. Audio is
silent during the held frame in `--mode insert` (there is no source audio
for a frozen moment that didn't exist before). A hold inside the clip or at
its start drops a subtitle/data track rather than copy it with timestamps that
no longer match the pushed picture (`dropped_non_av_streams: true` in the
result), as `fit.py --method speed` does; a hold of the last frame (`--mode
extend`, or no `--at`) pushes nothing and keeps it.

## pad.py — add black/silent padding at the start/end
```
pad.py INPUT [--start T] [--end T] [--color C] [-o OUT]
```
Distinct from `fit.py --fit pad`, which pads the *frame* (letterbox/
pillarbox bars around each existing frame) -- this pads the *timeline*:
extra seconds of solid colour and silence before and/or after the clip's
existing content (seconds or `mm:ss`). At least one of `--start`/`--end` must be > 0.

## speedramp.py — step through different speeds across a clip
```
speedramp.py INPUT --segment START-END:FACTOR [--segment ...] [-o OUT]
speedramp.py INPUT --speed FACTOR [--start TIME] [--end TIME] [-o OUT]
```
Distinct from `fit.py --duration --method speed`, which applies one
constant factor to the whole clip -- this takes a list of `--segment`
pieces (repeatable) covering the clip start to end with no gaps or
overlaps, each played at its own constant speed (pitch-preserving audio,
matching `fit.py`), then concatenates them: "speed up, then slow way down
for the punch, then speed back up," built from a few constant segments
rather than a continuous curve. `START`/`END` take seconds or `mm:ss`;
`FACTOR` is 0.05..20 (2.0 = twice as fast,
0.5 = half speed). Picking exactly where a ramp should ease in or out is a
judgement call for the calling agent, made concrete here as the segment
boundaries it supplies.
`--speed F --start A --end B` (since #676) is one span at F and the rest at 1x, the same command as
`--segment 0-A:1 --segment A-B:F --segment B-END:1`; `--start` defaults to 0 and `--end` to the clip's
end. It is either that or `--segment`, never both, and `--start`/`--end` without `--speed` are refused.
A subtitle/data track in the source is not carried into the retimed/concatenated
output; the result says so with `dropped_non_av_streams: true`.

## loop.py — repeat a clip
```
loop.py INPUT --times N | --duration T [--crossfade S | --boomerang] [-o OUT]
```
`--times` repeats the whole clip that many times back to back (2 =
original + 1 repeat). `--duration` instead loops (and trims the last
repeat) to hit an exact target length. For a background loop, an ambient
bed, or filling a fixed slot length with a short clip. Without `--crossfade`
the loop point is not smoothed: a clip that doesn't already loop cleanly
shows a visible cut/pop at each repeat.
`--crossfade S` makes the clip loop first: its last S seconds (whole frames)
fade into its first S, picture and sound, so each seam continues the motion.
One repeat is then the clip minus S (a 4 s clip with `--crossfade 1` repeats
every 3 s), S may be at most half the clip, and `--times 1` writes one
seamless loop file. The repeat is written losslessly to a temporary file
first, so the output still has a single lossy encode.
Every run except `--boomerang` measures the first seam of the written file
(`seam`: the picture step across it against the typical step between
neighbouring frames, and the sound level step in dB) and checks the length
against the request (`expected_duration`, within 1.5 frames).
`--boomerang` plays the clip forward, then backward (frames 0..N-1, then
N-2..1, repeated), so any clip loops without a jump and neither turnaround
frame is shown twice. `--times` then counts round trips (1 is allowed), and
`--duration` trims the last one. A boomerang is silent (reversed sound plays
backwards; a source's audio is dropped with a `notes` line), so add a bed with
`audio.py`. It holds the decoded clip in memory like `reverse.py` and warns
above ~2 GiB; a clip needs 3 frames at least, and one cycle at most 32767
(ffmpeg's `loop` filter).

## broll.py — cut away to a B-roll clip and come back
```
broll.py A.mp4 --insert B.mp4 --at T [--duration D | --end T2] [--from T3]
               [--insert ... --at ...] [--audio a|b|mix] [--pad-color black] [-o OUT]
```
A plays as it is; during each window B's picture is shown instead (scaled and
padded to A's displayed frame, A's fps; a 90° or 270° rotation swaps the
stored size), and A resumes at its own time when the window
ends -- a cutaway, not a splice, so the output is exactly as long as A. One
`--insert`/`--at` pair per cutaway (`--duration`, `--end`, `--from` are per
cutaway too, or given once for all; defaults 4 s and 0); windows may not
overlap or run past A's end, and B must have enough material from `--from`.
A still picture as B is shown for the whole window.
`--audio a` (default) keeps A's audio untouched and stream-copied; `b` replaces
it inside each window with B's; `mix` plays both. The output's length is
verified against A's.
A subtitle/data track in the source is not carried into the retimed/concatenated
output; the result says so with `dropped_non_av_streams: true`.

## grid.py — composite clips into a grid
```
grid.py CLIP1 CLIP2 [...] --cols N --rows N [--cell-width W] [--cell-height H]
                          [--label auto|none] [--font NAME] [--audio-from I]
                          [--pad] [-o OUT]
```
Letterboxes every clip into a common `--cell-width`x`--cell-height` cell (no
stretching) and tiles them `--cols`x`--rows`, filled left-to-right,
top-to-bottom -- the input count must equal cols*rows exactly. `--label auto`
(default) burns each clip's filename (extension stripped) into its cell's
bottom-right corner; `--label none` skips it. No audio unless `--audio-from`
picks one input's track by index -- mixing every clip's audio together is
rarely useful for a comparison grid, so this tool never does that silently.
Runs only as long as the shortest clip by default; `--pad` instead holds
each shorter clip's last frame (with silence) out to the longest. A still
picture fills its cell for the grid's length; a grid of stills only is refused.

