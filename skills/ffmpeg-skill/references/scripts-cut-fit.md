# Script reference — probe, cut, fit, crop

Detail file for `scripts.md`. Open for `probe.py`, `cut.py` (copy/accurate/smart, segments, word cuts, beat snap), `fit.py`, `crop.py` and `cropdetect.py`. Common flags, file-name rules and the time grammar are in `scripts-common.md`; `--help` on the script about to run is the full flag list.

## probe.py — inspect
```
probe.py INPUT... [--compact] [--field duration|video.fps|...] [--keyframes-near T[,T...] [--keyframe-window 5]]
```
`--keyframes-near` adds `keyframes`: for each time, the video keyframes within `--keyframe-window`
seconds, and the nearest of those at or before it (`before`) and at or after it (`after`; either is
`null` when none is within the window), in seconds from the file's start. These are where a stream copy can start, and where `cut.py --smart` stops re-encoding.
JSON with `duration`, `video{codec,width,height,fps,pix_fmt,color_space,rotation,variable_frame_rate_suspected,hdr,hdr_signal,bt2020_or_hdr,hdr_format,start_time}`
(`hdr`, and `hdr_signal` equal to it, is true only for a PQ / HLG transfer or Dolby Vision -- since 2.0;
`bt2020_or_hdr` also counts BT.2020 primaries on an SDR transfer, which `hdr_format` names "BT.2020 SDR"),
`audio{codec,channels,sample_rate,start_time}` (`start_time`: where the stream starts on the file's
own clock, `null` when unknown). `--compact` gives one line per file. `--field` prints one line
per file: a string as itself and any other value as JSON (`true`, `{"codec": ...}`), an empty
line for a field that is not there; with `--json` every line is JSON (a string quoted, a
missing field `null`).

## cut.py — cut / join segments
```
cut.py INPUT [--start T] [--end T | --duration T] [--segments A-B,C-D,... | --remove A-B,C-D,...] [--accurate | --smart] [--declick-ms 20 | --no-declick] [--edit-list | --no-edit-list] [--keep-hevc | --no-keep-hevc] [--vfr-guard sampled|average|off] [-o OUT]
cut.py INPUT --start T --end T --snap beats [--snap-tolerance 0.12] [--snap-source FILE] [--min-confidence 0.5]
cut.py INPUT --words words.json --word-segments 0-4,7-12 [--onset-search S] [--margin S] [--margin-lead S] [--margin-tail S]
cut.py INPUT --segments A-B,C-D [--audition DIR [--audition-seconds 2]]   # also a small clip of each join, cut from the written cut
```
Times accept `12.5`, `1:30`, `00:01:30.250`. Default is `-c copy` (snaps to
keyframes, instant, lossless); if the snapped result deviates more than
`--tolerance` (0.5 s) from the request, that segment is re-encoded automatically
(CRF 18: x264, or x265 Main10 with the source's own tags for an HDR or BT.2020 source;
an SDR HEVC source (not BT.2020: that keeps its Main10 line and colour tags) stays HEVC as x265 8-bit BT.709, on VideoToolbox or NVENC under `--hw`,
by default since 3.0.0 (`--keep-hevc`; `--no-keep-hevc` uses x264 as 2.x did);
`--codec` overrides all of them). `--accurate` always re-encodes; `--tolerance -1` never does for a keyframe snap
(a `--segments` join of open-GOP video, one whose later B-frame `.mp4`/`.mov` segment starts
between keyframes, or one that fails its check, still re-cuts).
A still picture is refused (`kind: input`): it has no length to cut, and `insert.py` makes a clip of it.
Multiple segments are concatenated in the order given. `--remove A-B,...` (2.24) is the inverse: the ranges are dropped (overlaps merged, clamped to the file) and what is left is cut as `--segments` would cut it; a leftover shorter than one frame is not kept, nor (to a video output) one that holds less than one frame of picture, such as sound that runs past the last frame (a note names it), and a removal that leaves nothing is refused. It does not combine with `--segments`, `--start` (even `--start 0`), `--end`, `--duration` or `--snap beats` (a snapped edge could move into a dropped range). Since 2.17.2 every join the re-encode makes fades the sound for `--declick-ms` (20 ms) on each side, so butted cuts do not click; `--no-declick` butts them as before, and a stream-copy join (sound copied) is not faded. The result reports `declick_ms` (null when there was no re-encoded join). stderr reports whether
the result was "lossless stream copy" or "re-encoded"; when the snap forced a
re-encode, the result's `lossless_alternative` names the nearest keyframe
`--start` that would stream-copy instead, so the trade can be offered.
A single `.mp4`/`.mov` stream copy keeps its MP4 edit list by default since
3.0.0 (`--edit-list`), so the picture starts at `--start`; `--no-edit-list`
shifts its timestamps to zero instead (`-avoid_negative_ts make_zero`, 2.x's
default), so the picture starts at the keyframe. With the edit list: `edit_list` and `stored_preroll_seconds` say so, `notes` warns that a
player which ignores edit lists shows the pre-roll, and the copy's length is
judged by its video (a copy that starts where asked but ends past `--tolerance`
re-encodes without offering another `--start`). `av_start_skew_seconds` is
audio start minus video start; a stream copy gets a note when it is more than
max(2 frames, 0.1 s) away from the source's own offset where the picture starts
(the keyframe the copy began from; `--start` with an edit list). It is
reported, not repaired. `-ss`/`-t` are passed to the microsecond; `--accurate`
seeks a second early and trims on the output side, so frames just before a
keyframe are kept. An `--accurate` re-encode of a video does not pass
`-avoid_negative_ts make_zero`, which shifted the picture by the AAC priming
(about 21 ms, more when a B-frame decode time is negative) while the sound
stayed at 0, and `fit.py --fps` then changed the frame count. A start that
lands on a frame leaves that frame at time 0. A start between frames begins on
the next source frame and may keep up to one frame of timestamp. A `.mp4`/`.mov`
edit list hides the priming. A source whose audio starts after its picture keeps
that offset. An audio-only `--accurate` cut
still uses `make_zero`; that priming is what `precision: codec_frame` counts
in the length, and it pads a sound that starts after `--start` with silence. A stream copy to an audio output
cannot: it starts at the sound's first packet, and an `audio_lead_dropped` warning (`{seconds,
segments}`) says how much silence it left out (from one frame of the picture on). Since 3.0.0 `keyframe_snapped` equals `start_snapped` (2.x: true
for every stream copy, `precision` `packet`); `start_snapped` is measured: true when a copied picture starts more
than a frame from `--start`, or when its start could not be measured (an unknown start is
never claimed exact); `null` under `--dry-run`.
`--smart` is the keyframe-aware cut for H.264. A cut point between keyframes is re-encoded only
from that point to the next keyframe (and, at the end, from the last keyframe to the end point);
the whole GOPs between are stream-copied. The re-encoded parts are encoded with libx264 matched to
the source stream: profile, level, pixel format, reorder depth (B-frames), frame size, SAR and
colour tags. Every part is written as MPEG-TS, so each keyframe carries its own SPS/PPS and the
decoder switches parameter sets at every join. The parts are joined with the concat demuxer, each
with its exact length stated, and the output keeps the source's time base. The sound is cut from
the source on the same frame grid and encoded once (AAC).

Before it is moved into place, the result is checked:
- the frame count, and one frame per frame duration (no gap, no repeat);
- every copied packet against the source's (MD5 with the parameter-set and delimiter NAL units
  removed);
- framemd5 of every re-encoded part against the same frames decoded from the output, and of the
  first 300 frames of each copied part against the source's;
- the output's stream parameters and time base against the source's.

These are reported in `smart.checks` and as `smart_*` verification steps, and `mode` is `smart`.
When the source cannot be matched, the result is `mode: accurate`, `reencode_reason` holds
`smart_fallback` and `smart: {applied: false, reason, reason_code}`. This happens for:
- a source that is not H.264 8-bit 4:2:0 in Baseline/Main/High;
- an interlaced, variable-rate or HDR source;
- an open GOP at a copy boundary;
- a picture that starts after its sound at a segment's start, or more than 32 segments with sound;
- an ffmpeg write that fails (x264 cannot make the matched High profile at `--quality 0`);
- an output other than `.mp4`/`.mov`/`.m4v`/`.mkv`;
- any check failing.

`--smart` with `--accurate` is refused. `probe.py --keyframes-near T` lists the keyframes around a
time.
`reencode_reason` lists every cause of a re-encode (`requested`, `codec`, `vfr`,
`vfr_inconclusive`, `pcm_container`, `copy_failed`, `stream_lost`, `tolerance`, `concat_fallback`,
`smart`, `smart_fallback`); under `--dry-run`, which does not write or measure the output cut (a `--segments` dry run reads the source's packets), `possible_reencode_reason`
lists the ones a real run may still add to a plan of `mode: copy` or `smart` (`tolerance`: where a
copy lands is measured only from the written file), and a `notes` line says so;
`--segments` adds `segment_precision`; `precision` and `least_exact_precision` are the least exact one
(since 3.0.0; 2.x's `precision` was the whole run's, `packet` only when nothing re-encoded).
A `--segments` video copy join adds `join_check` (`packets`, `expected_packets`,
`max_step_seconds`, `audio_offset_ms` per part, `audio_parts_checked`, `ok`: the
written file measured against the source) and `segment_end_snap_seconds` (where
each part's end moved to its keyframe).

**`--audition DIR` (#581)** writes, after the cut, a clip of each join cut from the written file (so a
stream copy's join is heard at the keyframes it landed on, a re-encode's on the frame) and
`DIR/index.json`: silence.py's document (`scripts-edit.md`), plus `path` (the cut's `mode`), `made_from` and the
clips' `commands`; `source_in` is where the next part begins on the source (its keyframe for a copy).
It needs two or more ranges and an existing `DIR`; a dry run writes nothing.

**Word-timed cuts (`--words`, `--word-segments`, #449).** `--word-segments 0-4,7-12` keeps inclusive
0-based word-index ranges of a whisper JSON (every word needs a timing: the indices count them all),
joined in order with `--declick-ms` like `--segments`, which it does not combine with. A range runs
from its first word's start less `--margin-lead` to its last word's end plus `--margin-tail`
(`--margin` is both; no default, so no margin unless asked), the start rounded down and the end up
to the source's frame grid; two ranges the margins make overlap meet at the middle. `--onset-search S`
looks `S` seconds either side of a start for where the sound rises (5 ms blocks: a 15 dB rise that
holds 30 ms, the one nearest the transcript time, never earlier than the previous word's midpoint)
and cuts from that: engines time a word after a pause early as often as late. With no rise there it
says `measured: null` and the transcript time stands. `word_segments` lists each range's words and
text, the transcript's times, the onset (`transcript`, `measured` or `reason`) and `cut`; a dry run
measures and writes nothing. `silence.py --margin-lead/--margin-tail` and `--sentence-*` already cut
dead air with a lead and a tail of their own.

**VFR guard (`--vfr-guard`).** `sampled` (default since 3.0.0): `cut.py` samples
the packet timestamps before every copy (up to five 6 s windows; no decoding) into
`vfr_check` (`measured`: `sampled_cfr`, `vfr` or `inconclusive`, plus `guard`) and
re-encodes only on `vfr` / `inconclusive` (reasons `vfr` / `vfr_inconclusive`), so a
phone clip at 29.98 against a nominal 30 copies. `average` (2.x's default): a source
whose nominal and average frame rates differ (`variable_frame_rate_suspected`)
re-encodes as `--accurate` (reason `vfr`), and is then sampled into `vfr_check`; a
`sampled_cfr` there adds a note naming `--vfr-guard sampled`. `off` samples and
keeps the copy with a note.
Irregular timing between the windows is not seen; `--accurate` is always available.

A source with no B-frames (iPhone "Most Compatible" H.264) cuts its parts as
every 2.x release did: from the keyframe at (or before) each start to the end
asked for, each part within `--tolerance`. A stream copy of video is also checked against the span its keyframes allow
(`copy_span`, #620): `snapped_segments` is `[[in, out], ...]`, where each copy can land (the
keyframe it begins at, the end keyframe or the requested end), and the written length is held to the sum of
those spans within one frame plus the source's reorder depth per part, not to `--tolerance`. A copy whose
in or out sits more than 0.25 s from the request adds the warning `copy_drift_large`. A multi-segment
copy also checks the written total against the request (`cut_total_duration`): its tolerance is the
smaller of `--tolerance` and the requested length, with a floor of one frame. A miss keeps the written copy with `verified: false` and a note
that suggests `--accurate`. On B-frame video a copied
`.mp4`/`.mov` part runs from the keyframe at (or before) its start to the first
keyframe at or after its end (never an earlier one), each end within
`--tolerance`, so the join is the source's own frames with no gaps; a later
segment that starts between keyframes there is re-cut (its hidden pre-roll
cannot cross a join). A source with **open GOPs** (x265's default, iPhone "High
Efficiency" HEVC) cannot be copied exactly across a join and is re-cut
(`concat_fallback`, named in `notes`). Every copy join is measured after it is
written (`join_check`): the frame count, each step at a join against the step
its parts predict, and each part's sound against its picture (audio packets
matched to the source; more than 5 ms off fails, a part with no unique match
is unmeasured). One that fails is re-cut. Only windows around the segments
(about 10 s each side, widened as needed) are read from the source, so a long
source costs what its segments do.
The parts are joined by stream copy only when they all copied and match: the
same streams with the same codec parameters, rotation, colour tags and
extradata. Otherwise every segment is **re-cut from
the source** into one re-encode (`concat_fallback`): frame-exact boundaries, the
audio's offset from the video kept, subtitles dropped and reported, and at most
32 segments per ffmpeg call. A segment shorter than one video frame is refused.
With `--accurate` the segments are always cut that way, in one encode (a part
encoded on its own ran an AAC frame past its picture, leaving a hole at every
join). A segment other than the last that runs past the end of the video is
ended with the video when it runs less than a frame past it, and otherwise keeps
its sound with the last frame held -- which forces the re-cut (`concat_fallback`,
named in `notes`). The last segment keeps the source's own sound-only tail.

**`--snap beats` (1.17)** moves each in/out point to the nearest *measured*
beat within `--snap-tolerance` seconds (default 0.12, about a quarter of a beat
at 120 BPM). The grid comes from the input's own audio, or from
`--snap-source` — either a `scenes.py --beats --json` document (no second
decode) or a separate music file. The snap happens *before* the
keyframe/tolerance decision, so lossless-vs-accurate is judged on where the cut
actually lands.

"Measured" is exact: the only points a cut may move onto are the
`supported_beats` — the grid points a measured onset actually marks — never the
full regular grid, which by construction runs on through a passage with no music
in it. A cut asked for inside that passage stays where it was asked for, and
`snap.grid` is `"supported"` with `snap.grid_points` saying how many there were.
`--min-confidence` must be greater than 0: at 0 every grid is "reliable",
including one measured from noise.

The number of in/out points never changes: a point with no beat inside the
tolerance is returned unchanged, and no point is ever invented. Three
`kind: input` refusals, nothing written:

- confidence below `--min-confidence` → *"no reliable beat grid in this audio
  (confidence 0.21, needs 0.5): cutting to invented beats would move your in/out
  points to times nothing in the audio supports. Re-run with `--snap none`, or
  pass `--snap-source` from a music bed."*
- no audio stream → names `--snap none`.
- no in/out point at all (a whole-file copy) → there is nothing to snap, and
  this tool never proposes cuts of its own.

Result: `snap.mode`, `snap.tolerance`, `snap.confidence`, `snap.tempo_bpm`,
`snap.moved` (one row per point, with `from`/`to`/`delta`/`snapped`),
`snap.snapped`, `snap.unchanged`, `snap.grid`, `snap.grid_points`, and
`snap.source` (`"measured"` or the path). In a `render.py` result, `snap.clips`
carries one entry per snapped clip with `clip` naming its index, and the first
entry's keys are repeated at the top level for a single-clip project. A clip
served from `--cache` was snapped when it was first rendered, and says so
(`source: "cache"`) rather than reporting `snap: null`. A `--snap-source`
document that does
not carry `beat_grid.supported_beats` (one written before 1.17) is refused
rather than treated as if every grid point were supported, as is one whose
`tempo_bpm` is null while it lists beats.
`render.py` forwards a project's `"snap": {"to": "beats", ...}` (project-wide
or per clip) to this flag and reports what came back.

## fit.py — target duration and/or aspect, an exact box, rotate/flip
```
fit.py INPUT [--duration T --method speed|trim [--from-center] [--max-speed 4]]
             [--aspect 16:9|9:16|1:1|4:5|W:H --fit pad|crop|blur [--width W] [--height H] [--pad-color black] [--pad-fill color|blur [--pad-blur 20]]]
             [--rotate 90|180|270] [--flip h|v] [--fps N] [-o OUT]
fit.py INPUT --aspect W:H --fit crop --crop-path FILE [--crop-path-interp step|linear] [--width W] [--height H] [--fps N] [-o OUT]
fit.py INPUT --rect W:H[:X:Y] [--fps N] [-o OUT]
             [--zoom in|out [--zoom-amount 1.3] [--zoom-start S] [--zoom-duration S] [--crop-x X] [--crop-y Y]]
```
`speed` retimes video and audio together (pitch-preserving `atempo`). For
factors above 1.15 or below 1/1.15, choose an explicit `--method speed`
or a slow-motion filter when stretching. The result reports `large_speed_change`.
An implicit large retime fails with `fit_method_required`. The separate
`--max-speed` limit still applies. For slow motion add `--smooth blend`
(frame blending, fast) or `--smooth interpolate` (motion-compensated
`minterpolate`, fluid but roughly 10-20x slower than realtime; its frames are
made at `--fps` when given, else at the source's rate). `trim` keeps
the head (or the middle with `--from-center`). `--width`/`--height` set the
output size: give one and the other follows the aspect (source aspect if
`--aspect` isn't also given); give both for an exact frame. `--rotate` applies
a new clockwise rotation (90/180/270 swap width/height for 90 and 270 — this
is separate from the rotation *metadata* fit.py already reads to size a
source correctly); `--flip h|v` mirrors the picture; both can combine, rotate
first. `--fps` forces a constant frame rate; VFR sources are conformed
automatically even without it.
`--pad-fill blur` fills the letterbox/pillarbox bars with a blurred, scaled-to-cover copy
of the frame (the look every phone editor gives landscape footage posted as a Short/Reel)
instead of the solid `--pad-color`; `--pad-blur` is the blur radius. `export.py --fit pad`
takes the same two flags. `--fit blur` (1.14) is the same fill named in one word and with the
background dimmed (`eq brightness=-0.15`) so the picture in front reads as the subject: the
whole frame is kept (nothing cropped), the borders are a blurred copy of it rather than black.
A delivery template asks for it as `"frame": {"aspect": "9:16", "fit": "blur"}`, or
`render.py --template tiktok clip.mp4 --fit blur`. The dimming is applied to SDR sources only:
an `eq` on PQ/HLG code values is not the −15 % perceptual dim it is on SDR, so an HDR source
keeps a blurred but undimmed background (and is never silently tone-mapped); `info` says so.
After a reframe (`--aspect`, `--width`, `--height`) the result's `picture` says where the
picture sits in the frame written: `{x, y, width, height}`, `frame_share` (its share of the
frame's area), `scale` (its width over the source's) and, for `--fit crop`, the source
pixels `cropped` on each side. It is measured by running the frame's own filters on a
uniform frame (no decode of the source), so a 202x360 frame holding a 202x114 picture is told
apart from a full-frame crop without a contact sheet; `subject_framing` stays unverified.
After a crop with a discarded margin, `crop_check` samples the kept source time
range and checks where luma motion falls. It uses edge detail when motion falls
below its measurement threshold. A `crop_content_off_centre` warning may suggest
`--crop-x` or `--crop-y`. An unavailable measurement reports `unmeasured`.
The warning can flag an individual sample even when most motion stayed in frame.
Use `look.py OUTPUT --at TIME` for each `crop_check.review_points[].output_time_estimate`
that is available. To compare a trimmed or retimed output with its input, extract the
source frame separately using the point's `source_time`. The window itself is data before anything
runs: `crop` (dry run, plan and result) gives `{x, y, width, height}` in source pixels and the
scaled frame's offset (#581). `--fit pad` and `--fit blur` state `placed` the same way: the picture's
`{x, y, width, height}` in the frame, `scale`, and the source size, which `picture` measures after a run.
`--crop-path FILE` (#803) moves the `--fit crop` window over time: a `detection-skill/reframe@1` document (`windows[]` of
`{t, shot, x, y, ...}`, one `window` size, `frame_size` checked against the input) or `{"width", "height", "points": [{"t", "x", "y"}]}`,
`t` in seconds on the input's clock and `x`/`y` the window's top-left in the displayed frame. The window (even size, same shape as
`--aspect`) is scaled to the output size; `--crop-path-interp linear` (default) moves between points, `step` holds the earlier one,
and two points at one time or a new reframe `shot` are a cut on one frame. A path shorter than the clip holds its first point before
`first_t` and its last after `last_t` and says so in `notes`. The result's `crop_path` is `{source, schema, points, interpolation,
window, first_t, last_t, clamped_points}` (`clamped_points` is 0: a window outside the frame is refused, `crop_path_window`, never moved;
an unreadable or empty path is `crop_path_invalid`); `crop`, `picture` and `crop_check` are not reported. It is refused beside
`--crop-x/-y`, `--rect`, `--zoom`, `--duration`, `--rotate` and `--flip`. Long paths go to ffmpeg as a `sendcmd` file, not one expression.
`--duration` on a still picture is refused (it has no length: `insert.py` makes a clip of it).
`--zoom in|out` (#647) is a timed push-in or pull-out of the delivered frame (after the
reframe, before the fades): linear from 1 to `--zoom-amount` (in; out goes back), between
`--zoom-start` (output seconds, default 0) and `--zoom-start + --zoom-duration` (default: the
end), the start zoom before and the end zoom held after, toward `--crop-x`/`--crop-y` (with
`--fit crop` the same anchor places the crop). Each frame is scaled (lanczos) and cropped back,
so every frame keeps its timestamp; the zoomed frame is the delivered one upscaled, with no
added detail. An amount of 1 or less (or one that scales the frame past 16384 px), a start at
or past the output's end, a move past it, and
`--zoom` on a still (`insert.py --zoom` animates one) are refused. The result's `zoom` reports
the move, and `zoom.check` compares the output's frame count, timestamps, duration and rate with
the source's packets; it is `measured: false` when the run also trims, retimes or regrids.

## crop.py — alias of `fit.py --rect`
```
crop.py INPUT --width W --height H [--x X --y Y | --center] [-o OUT]
crop.py INPUT --rect W:H[:X:Y] [-o OUT]
```
Since 4.19 (#683) an alias: it runs the code `fit.py --rect W:H:X:Y` runs and writes the same
file, and is left out of the tool count and `tools/list` (`alias_of: fit` in the contract).
Without `--x/--y` (or with `--center`, or `--rect W:H`) the box is centred: x = (source width -
W) / 2, rounded down. `fit.py --rect` takes no other reframe option in the same run.
Crops to a literal `{x, y, width, height}` rectangle in source pixels —
distinct from `fit.py --fit crop`, which crops to an *aspect ratio* and picks
the rectangle for you. Use this when the rectangle is already known (a
face-detection box, a saved crop, a hand-picked region). The rectangle must
lie entirely inside the source frame (after accounting for display rotation);
`--width`/`--height` must be even (4:2:0 chroma) and are refused, never
rounded, if they aren't; an odd `--x`/`--y` is taken as given. The source's
subtitle track is kept (converted to mov_text in MP4/MOV, SubRip in Matroska);
`dropped_non_av_streams: true` says a subtitle or data stream is not in the output: the
container refused it. A refused data stream (a timecode track) is retried away alone, so the
subtitles beside it stay (`non_av_streams_dropped` fallback, `dropped: ["data"]`).

## cropdetect.py — measure black bars, report the crop rectangle
```
cropdetect.py INPUT [--seconds N] [--samples N] [--limit F] [--round N] [--motion-centre]
```
Measurement only -- writes no file. Samples `--samples` windows spread
across the file (default 5, totalling `--seconds` 10s of footage) and
reports the crop rectangle FFmpeg's `cropdetect` filter found most often, as
`{x, y, width, height}` ready to hand to `fit.py --rect W:H:X:Y`. `source_width` /
`source_height` are that same displayed frame: a 90° or 270° rotation swaps
the stored size, because the filter measures the picture after ffmpeg applies
the tag. Distinct from
`fit.py --fit crop`, which crops to a target aspect ratio it computes
itself with no black-bar measurement involved. A rectangle that matches the
full source frame means no bars were found: a picture that reaches every edge
is reported as the frame itself, and `--round` (default 16) rounds a detected
crop only (1080 is not a multiple of 16). Does not decide whether
removing detected bars is wanted -- genuine letterboxed content (a
scope-ratio film in a 16:9 frame) "detects" the same way as accidental
bars; look at the frame before cropping it away. `windows` / `windows_failed`
say how many windows were sampled and how many ffmpeg could not decode (those
are skipped, with a `cropdetect_windows_failed` warning; all of them failing is
a `kind: ffmpeg` failure). `--limit` is a fraction of the top pixel code, 0..1;
`--limit 1` is written to FFmpeg as that top code (255 for an 8-bit source), since
FFmpeg reads a bare `1` as code 1.

`--motion-centre` (1.18) reports the motion centroid once per second, sampled
across the same windows: `motion_centre: [{time, x, y, x_frac, y_frac, motion}]`,
`x`/`y` in source pixels and `x_frac`/`y_frac` as a 0..1 fraction of
`source_width`/`source_height`. A frame with no measured motion in a window
reports `x`/`y`/`x_frac`/`y_frac: null` and `motion: 0`. Report only, like the
crop rectangle above -- this hands the calling agent numbers to reframe a 9:16
crop with; it never picks the subject or the crop box itself.

