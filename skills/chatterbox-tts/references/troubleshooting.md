# Troubleshooting

Follow the [setup approval steps](../SKILL.md#check-and-set-up) before running a repair with `--yes`.

| Symptom | Fix |
|---|---|
| “Model 'x' is not downloaded” or “Not set up yet” | Run `setup --models x` for the plan, then repeat with `--yes` after approval. |
| Reference duration error or clone speaks too fast | See [recording requirements](models.md#reference-recording). |
| `No module named 'pkg_resources'` | Rerun `setup --yes` to pin `setuptools<81` for the Perth watermarker. |
| A dozen seconds of trailing noise, or no Nano or Chinese fine-tune | The older PyPI release uses Multilingual V2 and lacks those models. Rerun `setup --yes` to install from GitHub. |
| `s3gen weights do not match` with `--model zh` | Rerun `setup --models zh --yes`. The worker links `s3gen_v3.pt` as `s3gen.pt` under `~/.local/share/chatterbox-tts/models/zh-cmn` and allows only two tokenizer buffers to be missing. |
| Missing or extra words, noise at the start or end | Listen to each take and regenerate with `--n 3` or a different seed. An overlong take often has trailing noise. |
| Chinese misreads | Keep [Simplified conversion](models.md#generation) enabled. |
| Raw WAV only | Install `ffmpeg` and regenerate with post-processing enabled. |
| Sandbox blocks setup | Approve access to the network and [installation paths](hardware.md#disk-and-paths), or run the setup command with `--yes` in your terminal. |

## Check a batch

Install faster-whisper in a separate environment and compare each transcript with its line.

```
pip install faster-whisper
python -c "
from faster_whisper import WhisperModel
m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
segs, _ = m.transcribe('chatterbox-tts-output/<folder>/<id>-seed<seed>.wav', beam_size=5)
print(''.join(s.text for s in segs))"
```

Whisper can hear Claude as Cloud and produce Simplified Chinese or homophones. Before comparing, normalize both sides to lowercase without punctuation, using Simplified Chinese or pinyin for Chinese.
