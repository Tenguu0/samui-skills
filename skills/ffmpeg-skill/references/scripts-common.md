# Script reference — common flags, file names, time grammar

Detail file for `scripts.md`. Open for the flags every tool shares, `--dry-run`/`--hw`/`--codec` semantics, unusable-input and output refusals, and the time grammar. Verdict thresholds and platform targets stay in `scripts.md`; `--help` on the script about to run is the full flag list.

## Common flags (every tool)

Every script prints the same information with `--help`; All scripts accept `--dry-run`, `--json`, `--json-brief` (since 1.11.0: the same JSON result trimmed to `status`, `output`, `dry_run`, `verified`, a compact `summary` of the output probe -- duration_s, width, height, fps, vcodec, acodec, channels, and lufs when measured -- the tool's own keys, and the count of commands instead of the command lines; it implies `--json`, leaves `--json`'s own output untouched, and failures print the usual full failure document), `--fast`, `--progress`, `--timeout SECONDS`, `--overwrite`, `--plan FILE` (the dry run written as a plan document that `render.py FILE` executes later; see render.py; `render.py` and `verify.py` refuse it), `-o OUT` (except `probe`, `check`, `cropdetect`, `scenes`, `batch` and `verify`, which take none); every re-encoding tool and `export.py` also take `--hw`/`--no-hw` (h264/hevc/prores on Apple VideoToolbox, Apple Silicon only, CRF mapped to `-q:v`; off macOS SDR h264/hevc on NVIDIA NVENC when `ffmpeg -encoders` lists `h264_nvenc`/`hevc_nvenc`, CRF+1 as `-cq`; AV1 stays on the CPU; a job VideoToolbox or NVENC itself refuses -- the encoder cannot open (an NVENC driver too old, no NVIDIA GPU) or its compression session fails -- is re-encoded on the CPU and reported in `hw.fallback`/`hw.notes`, any other failure is not retried; a GPU encode adds a `notes` line that its quality is not CRF-equivalent; `FFMPEG_SKILL_HW=1` makes it the default for every tool except `export.py`, whose delivery presets need `--hw` itself; `render.py`/`batch.py --hw`/`--no-hw` apply to every stage, export included; results name the `encoder` that ran); every editing tool that re-encodes (not `export.py`, whose preset decides the codec) also takes `--codec h264|hevc|av1|prores` (the encoder for the re-encode; default x264 for SDR, x265 Main10 for HDR, unchanged) and `--quality N` (CRF scale, default 18 -- 30 for `proxy.py`; up to 63 for av1; ignored by prores). 2.0 removed `--crf` from these tools (it was `--quality`'s alias); `export.py` keeps its own `--crf`, which is not an alias. Every tool refuses (`kind: input`, `error.reason: output_exists`, before anything runs) to replace an existing output unless `--overwrite` is given. Refusals carry `error.reason` and `error.details` (the facts behind the message; `contract --json` → `json_output.error_reasons`), and what a run decided on its own -- a stale output lock taken over, no lock possible, a plan input nobody fingerprinted, an odd-sized frame scaled to even, subtitle streams dropped on a retry (with the first attempt's error), a font substituted, a measurement skipped under `--dry-run`, an encoder list that could not be read, an invalid `FFMPEG_SKILL_TIMEOUT`, and every `warning:` line -- is in `diagnostics: {warnings, fallbacks, skipped}` as well as on stderr (codes: `contract --json` → `json_output.diagnostic_codes`). `--codec av1`/`prores` with no encoder for it refuses `kind: missing_tool`, `error.reason: encoder_missing`; when the encoder list could not be read at all, `kind: ffmpeg`, `encoder_list_unreadable`. Tools that draw text (`overlay.py --text`, `graphics.py`, `caption.py`, `grid.py --label auto`) report `font_used: {asked, file, family, how, substituted}`. `--codec hevc` on SDR writes 8-bit BT.709 HEVC (`hvc1`), `av1` uses SVT-AV1 (libaom fallback), `prores` is 422 HQ and needs an explicit `-o NAME.mov` (or `.mkv`), `h264` refuses an HDR source (`kind: input`, run `color.py --to-sdr` first). `export.py` keeps choosing the codec from its preset and has neither `--codec` nor `--quality`; a `render.py` project cannot choose a codec either -- but `--dry-run` only guarantees nothing is written for writing tools: `probe` (read-only, `--dry-run` changes nothing) still runs ffprobe, and with `--analyze` ffmpeg to sample picture levels, `check`/`sync`/`multicam`/`scenes`/`cropdetect`/`report`/`silence`/`loudness`/`stabilize` still run their ffmpeg/ffprobe measurements (a dry-run plan rests on real numbers; they just don't write the final artifact), `overlay` measures a multi-line `--text`'s lines on FFmpeg 8.0, 8.0.1 and 8.1.0 (one drawtext on a generated frame), `metadata` with `--auto-chapters` and `cut` with `--snap beats` decode the input for their measurement, `render` and `batch` run each stage or step as its own dry run (so a measuring stage measures an input that exists), and `verify` accepts the flag but ignores it entirely (its document says `dry_run: false` and a note says so). Exact per-tool semantics: `contract --json`'s `dry_run` field (or `docs/contract.md`).

## File names and unusable inputs (every tool)

A still whose name holds a `%` (`a%20b.png`, `logo%d.png`) is read as that one file, never as a
numbered sequence. A relative path with a colon given to `--srt`, `--ass`, `--lut`, `--font-file`
or `--fonts-dir` works as written (`./a:b.srt`, `a:b.srt`). An input whose name starts with `-`
is read as a file: pass it after `--` or as `./-name.mp4`; an output starting with `-` is refused
(`output_looks_like_option`; pass `./NAME`). For the primary media input, before ffprobe runs:
`kind: input` with a hint, `input_is_directory`, `input_empty` (0 bytes) or
`input_permission_denied` (the file or a directory on the way to it is not readable; a path that
is not there is "input not found"); `input_not_media` comes after, when ffprobe cannot read it.
A side file (`--lut`, `--srt`, a font) is checked by its own flag, and a tool's own preflight
(`render.py`'s project and template inputs, `join.py --list`) runs before this one; either may
word the same problem differently, without these reasons.
For the output, before ffmpeg runs: `output_extension_missing` and
`output_extension_unknown` (an extension the installed FFmpeg has no muxer for, such as
`out.xyz`; a command that names its format with `-f` is exempt).

## Time grammar (time-taking flags except audio bed starts, 1.9)

One parser, `time_arg()`, behind every `--start`, `--end`, `--at`, `--from`,
`--duration`, `--segments`, cue file and project field: seconds (`12.5`),
`mm:ss(.fff)` (`1:30`), `hh:mm:ss(.fff)` (`00:01:30.250`; a comma also works,
as in SRT). A four-part `hh:mm:ss:ff` is SMPTE non-drop-frame timecode at the
source's frame rate; append `@fps` (`00:01:02:15@29.97`) to name the rate
yourself, which is the only way for a tool with no input file (`caption.py
--text` without a video, and `--fps` there). A four-part value with no fps
anywhere is `kind: input` naming the flag, as is a field that is not a plain
number (`1:-30`, `0:1e1`) or minutes or seconds of 60 or more (`1:90`; the first
field is not bounded, so `90:00` is 90 minutes; an `.srt` file's own times are
read as FFmpeg reads them). Nothing else about times differs between tools. `audio.py --music-start` and `--effects-start` instead take numeric seconds only.

