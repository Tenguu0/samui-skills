# Models and generation

| `--model` | Version | Params | Languages | Voice |
|---|---|---|---|---|
| `nano` | Nano | 110M | English | Clone only |
| `turbo` | Turbo | 350M | English | Clone only, with `[laugh]` `[chuckle]` `[cough]` |
| `en` | Original | 500M | English | Built-in or clone |
| `multi` | Multilingual V3 | 500M | 23 | Built-in or clone |
| `zh` | Chinese fine-tune (zh-cmn) | 500M | Chinese | Built-in or clone |

`multi` accepts `--lang` (default `en`). Codes are `ar da de el en es fi fr he hi it ja ko ms nl no pl pt ru sv sw tr zh`. [Upstream Chatterbox](https://github.com/resemble-ai/chatterbox)

## Reference recording

`clone` requires `--ref` with a clean WAV or MP3 of one speaker, free of music and background noise. Use 5–10 seconds. Recordings under 5 seconds fail the duration check when `ffprobe` can read them. No transcript is needed.

Match the reference language and tone to the line. Nano spoke 10–20% faster than the reference in tests. Record more slowly to slow the clone down. For cross-language cloning, see the [flag mapping](../SKILL.md#map-the-request).

## Generation

- Supply text with `--text`, `--text-file`, or `--jobs`. Batch input (`lines.json`) loads the model once. Only `text` is required. Use `lang` for multilingual jobs.
  ```json
  [{"id": "bartender-en-01", "text": "..."}, {"id": "bartender-fr-01", "text": "...", "lang": "fr"}]
  ```
- `--n` defaults to 1 take per line and accepts 1–10. Seeds vary the tone and rhythm. With `--seed`, seeds count up from the given value. Otherwise they are random. A batch shares the same set of seeds across lines.
- Chinese text is converted to Simplified in `zh` and in `multi` jobs using Chinese (`--lang zh`). `--no-t2s` skips conversion.
- `--dry-run` lists takes and the destination without generating. `--device cpu|cuda` overrides the setup device, which falls back to CPU.
- Output goes to `./chatterbox-tts-output/<time>-<name>/`. Use `--out-dir` to change the parent and `--name` to set the folder label. Files use `<id>-seed<seed>`. The folder contains raw WAVs in `raw/`, `manifest.json` (original and model input text, reference, seed, model, device, timings, and `--request` wording), and `index.html` when a take succeeds.
- With `ffmpeg`, output also includes WAV and MP3 with trimmed silence, a 30 ms fade-out, and loudness set to -16 LUFS. Use `--loudness` to change the target or `--formats` to choose MP3 and/or OGG alongside WAV. `--no-post` or missing `ffmpeg` leaves only raw audio.

## Test results

- English lines correct: Nano 5/5, Turbo 4/5 (added “a” in “for a review”), Original 6/8 (Claude Code heard as “Log Code” in the clone and “Clog Code” in the built-in voice), Multilingual V3 3/8 (PR heard as “par” or “proof”).
- Traditional input misread common phrases (帶著相機, 海邊). After Simplified conversion, the Chinese fine-tune's built-in voice got the line right.
- On 20 mixed Chinese-English lines, Multilingual V3 and the Chinese fine-tune each got 0 right in Traditional and 7 in Simplified. CLI was heard as “Key”, PR as 帕 or 啪, and commit as 孔密. Use another model for Chinese voice work.
- Multilingual V3 usually got everyday sentences right but often misread English terms such as PR, CLI and Claude Code. French and Portuguese scored best, Turkish worst.
