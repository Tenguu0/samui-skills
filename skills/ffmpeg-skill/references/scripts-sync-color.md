# Script reference — sync and color

Detail file for `scripts.md`. Open for `sync.py` offset/drift alignment and `color.py` HDR-to-SDR, LUTs, correction, legalize, retag and Dolby Vision. Common flags, file-name rules and the time grammar are in `scripts-common.md`; `--help` on the script about to run is the full flag list.

## sync.py — offset detection, alignment, drift correction
```
sync.py REFERENCE SOURCE [SOURCE ...] [--json] [--max-offset 30] [--analyze-seconds 120]
        [--fix-drift [--drift-window 60]] [--replace-audio | --trim-second] [-o OUT]
```
Cross-correlates loudness envelopes: coarse FFT search (20 ms), then a direct
1 ms refinement (pure Python, a 2-minute window takes ~1-3 s). Positive offset
= the source recording started later, so `--trim-second`/`--replace-audio` delay it by that
much (a negative one drops its first -offset seconds). `--replace-audio` writes the reference
video with the source file's audio aligned (video stream copied); the output
keeps the reference's full length -- a shorter or head-trimmed source file is
padded with silence, never allowed to cut the picture.
`--trim-second` writes the source file shifted to the reference timeline. A video source file is
re-encoded from the frame at the trim point (a stream copy would start at the keyframe before it);
a sound-only one is stream-copied (to the packet: within an AAC frame). Its start timecode moves
with the trim or the padded head.
`--fix-drift` measures the offset again near the end of the overlap, reports
the clock difference in ppm, and resamples the source file so a 60-minute
take stays in sync (typical consumer devices drift 20-500 ppm = up to 1.8 s/h).
Use it whenever the recording is longer than ~10 minutes. A correction that
could not be measured is skipped and says why: `drift_skipped_reason` is
`too_short` (no tail window far enough from the head) or `low_confidence`
(top level for one source, and in each `sources` entry; null when applied).
Check `confidence`
(0–1, normalised correlation with a runner-up penalty: the best other peak more than five
steps from the winner); below 0.3 the match is doubtful. Since A126 the runner-up is never the
winner's own neighbour, which held an exact match at 0.59, so a clean match can read near 1.0 and a
tie between two offsets reads at most 0.5. The benchmark below was measured with the earlier runner-up and has
not been re-run since; on real dialogue/music (±30 s offsets, gain, noise, EQ):
with the default 120 s window 40/40 within 10 ms (max 1.1 ms); with a 60 s
window 95 %, misses flagged below 0.3. Keep `--analyze-seconds` at least 4×
`--max-offset` (default 120 s vs 30 s): lags with under 35 % overlap are
ignored, so an offset larger than ~60 % of the window cannot be found.

**One reference, 1+ SOURCE (1.18).** With exactly one SOURCE the CLI keeps its
original shape byte for byte -- `second`, `offset_seconds`, `confidence`,
`meaning`, `drift` at the top level, `--replace-audio`/`--trim-second`
available -- with the same measurement additively mirrored under a new
`sources: [{path, offset_s, confidence, drift_ppm}]` list. With 2+ SOURCEs the
result is one offsets JSON, `{reference, sources: [...]}`, and no flat
`second`/`offset_seconds` (there is no single pair to put there);
`--replace-audio`/`--trim-second` refuse with `kind: input`, since each writes
one synced output and there is more than one source to choose from. This is
the same offset/drift measurement `multicam.py` already loops over per camera
internally (it imports `sync.measure_offset`); `sync.py`'s own N-source CLI
now exposes that loop directly, for aligning cameras without cutting between
them.

## color.py — HDR to SDR, LUTs, colour tags, Dolby Vision
```
color.py INPUT --to-sdr [--tonemap hable|mobius|reinhard|clip|linear|gamma] [--peak 1000] [--desat 0] [-o OUT]
color.py INPUT --lut grade.cube [--lut-strength 0..1] [-o OUT]
color.py INPUT --retag bt709|bt2020-pq|bt2020-hlg|bt601 [-o OUT]      # metadata only, stream copy (checked with ffprobe)
color.py INPUT --strip-dovi [-o OUT]                                 # drop the Dolby Vision RPU, keep the HLG/HDR10 base layer (stream copy)
color.py INPUT --to-sdr|--lut F|--correct ... --legalize bt709|ebu-r103                 # legal-range clamp after the 4:2:0 conversion, measured
color.py INPUT --correct [--exposure -3..3] [--contrast 0..2] [--saturation 0..2] [--gamma 0.1..10]
         [--temperature 2000..12000] [--tint -1..1] [--lift -1..1] [--gain -1..1]
         [--levels-in-black 0..255] [--levels-in-white 0..255] [--levels-out-black 0..255] [--levels-out-white 0..255]
         [--curves color_negative|cross_process|darker|increase_contrast|lighter|linear_contrast|medium_contrast|negative|strong_contrast|vintage] [-o OUT]
color.py INPUT --correct ... | --lut grade.cube ... -o OUT.mov [--keep-alpha [--alpha-codec prores4444|qtrle|png|vp9] [--alpha-mode straight|premultiplied] [--source-alpha-mode straight|premultiplied] | --drop-alpha]
```
`--source-alpha-mode premultiplied` (with `--keep-alpha`, #453) says the source stores its colour already
multiplied by the alpha: the colour is divided by the alpha (RGB, alpha 0 left as it is) before the
grade and multiplied again after, so a lift, a gamma or a LUT grades the straight colour and a partly
transparent edge is not lifted or darkened. The written colour is premultiplied (`alpha_mode`) unless
`--alpha-mode straight` is given; the alpha is not touched. The mode is named in the result's
`source_alpha_mode` and the `alpha` step. `straight` (default) grades the colour as stored, as before;
without `--keep-alpha` the flag is refused (`error.reason` `source_alpha_mode_needs_keep_alpha`).
`--keep-alpha` (with `--correct` or `--lut`) grades an alpha clip and keeps its alpha: the alpha is
split off before the grade, never touched, and merged back in front of the alpha line (ProRes 4444
by default, `--alpha-codec qtrle|png|vp9`); the grade runs at 4:4:4 and the source's colour tags are
kept (no BT.709 conversion, as `--codec prores`). An RGB source that is neither HDR nor BT.2020 (qtrle, PNG in `.mov`) has no matrix
to keep: a ProRes 4444 or VP9 line of it is BT.709 YUV and tagged BT.709 (an HDR or BT.2020 one is not: FFmpeg's own conversion makes its YUV, as before), a qtrle or PNG line keeps
its RGB. The `alpha` step compares the written alpha with
the source's frame by frame on 64x36 copies, each within 2 of 255. A source without an alpha plane is
refused. Without `--keep-alpha`, a grade of a source whose alpha is used writes opaque H.264 and the
`alpha` step fails (`reason: alpha_dropped`, `verified: false`); `--drop-alpha` makes it a note
instead. `--retag`/`--strip-dovi` are stream copies and keep the alpha as they keep every pixel;
when `--retag`'s copy cannot carry the tags it falls back to an H.264 re-encode, which holds no
alpha, and on a source whose alpha is used that run's `alpha` step fails (`alpha_dropped`).
A source that stores an alpha plane whose alpha cannot be read fails the step too
(`source_alpha_unmeasured`), and a VP9 source with alpha needs the libvpx-vp9 decoder
(`error.reason: decoder_missing` without it).
`--correct` is typed primary colour correction, no filter string ever accepted:
`--exposure`/`--contrast`/`--saturation`/`--gamma` (`exposure`/`eq` filters),
`--temperature`/`--tint`/`--lift`/`--gain` (`colortemperature`/`colorbalance`
filters — `--tint` sets midtones, `--lift` shadows, `--gain` highlights, a
classic three-way correction), `--levels-*` (`colorlevels`, 8-bit units
converted to the filter's own 0..1 range, only added to the chain when at
least one is given) and `--curves` (the `curves` filter's own built-in
presets, only added when given). Every flag is range-checked against this
script's own safe subset of what `ffmpeg -h filter=<name>` documents before
ffmpeg runs. `--json`'s `measurements` reports `analyze_levels()` (signalstats
luma/saturation) for input and output side by side.

`--legalize bt709|ebu-r103` (with `--to-sdr`, `--lut` or `--correct`; `--correct` with no
correction values clamps only) is the last filter before the encoder: the picture is made 8-bit
4:2:0 (a full-range source is scaled to limited range first) and every luma and chroma sample is clamped (`lutyuv` `clip()`) into the limits `check.py
--levels` counts against. Clamping after the subsampling matters: a clamp ahead of it lets the
chroma filter's overshoot put samples back out. The written file is then measured the same way
(`legalize.output`), and the `legal_levels` verification step fails when one frame keeps more than
1 % of its luma or chroma samples out: the encoder's error around a hard-clamped area can move a
few decoded samples a code or more past the limit (a `legalize_residual` warning gives the
shares; a lower `--quality` value shrinks them). Refused with `--retag`/`--strip-dovi` (stream
copies) and with `--codec` other than h264 or `--keep-alpha` (its alpha line), which would convert the
clamped picture again; `--drop-alpha` combines with it.

iPhone "HDR" video is Dolby Vision profile 8.4 on an HLG base layer:
`probe.py` reports `hdr_format: Dolby Vision profile 8` and `--to-sdr`
tone-maps it from the HLG base layer. When the user wants to keep HDR but
players mis-render the DV layer, `--strip-dovi` removes it losslessly.
`--to-sdr` does a real conversion: linearise (zscale, PQ or HLG, 1.0 = 100 nits),
tone-map the source peak to SDR white (`--peak` nits for PQ, default 1000; HLG
always peaks at 1000; default `hable`, `mobius` keeps more highlight detail; FFmpeg's CPU
`tonemap` filter has no BT.2390 curve), then BT.709 gamma + matrix. `look.py` shows an
HDR source through the same chain at its defaults. Refuses when probe says the
input is not HDR unless `--force`. `--lut` applies a 3D .cube with
tetrahedral interpolation (Log→709 conversions, creative looks); blend with
`--lut-strength`. Everything else in the skill assumes SDR BT.709, so run this
first on HDR or Log sources.

`--retag` relabels, never converts. H.264, HEVC, MPEG-2, AV1 and VP9 carry
their colour description in the stream itself, and decoders read that before
the container's, so the stream copy rewrites it with the codec's
`*_metadata` bitstream filter (the coded pictures are untouched) as well as
the container's `colr`/Colour. Every run then probes the output, stream and
first decoded frame (from FFmpeg 8.1 the two can disagree): when either
still reads other tags (a codec without such a filter, or a build that lacks
it) or the copy fails, the video is re-encoded with the tags on its frames
(`setparams`), `reencoded: true` and a `notes` line say so, and the check is
`verification`'s `color_tags` step. Tags that are still wrong after the
re-encode fail the run with `kind: verification`. The re-encode is H.264
unless `--codec` says otherwise, so an output container that cannot hold it
(`.webm`) is refused before it runs (`kind: input`, reason `output_container_codecs`) instead of
completing with the old tags.

