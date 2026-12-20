# Hardware and storage

- `setup --backend auto` (default) selects `cuda` when `doctor` detects NVIDIA, `mps` on a Mac with Apple Silicon, and `cpu` otherwise. `setup --backend cuda` installs CUDA PyTorch. `--device cuda` selects it for generation.
- On Windows, install WSL2 (Ubuntu) and run Claude Code or Codex inside it with the `cpu` backend.
- `doctor --json` and `setup --json` print the system check and setup plan as JSON. The setup output is JSON only when `--yes` is omitted.

## macOS

- Apple Silicon: `setup --backend auto` selects `mps` and installs the standard macOS PyTorch build from PyPI. Generation sets `PYTORCH_ENABLE_MPS_FALLBACK=1`, so the few operations MPS lacks run on the CPU. `--device cpu` also works.
- Intel Macs are not supported: Chatterbox pins PyTorch 2.6, which has no Intel macOS build.
- Install the tools first: Xcode Command Line Tools for `git`, Homebrew for `uv` and `ffmpeg`.

```bash
xcode-select --install
brew install uv ffmpeg
```

## CPU timings

Median per line after model load on a 6-core Intel Core Ultra 5 laptop.

| Model | Built-in voice | Clone |
|---|---|---|
| Nano | — | ~4 s |
| Turbo | — | ~9 s |
| Original (`en`) | ~18 s | ~20 s |
| Multilingual V3 | ~20 s | ~24 s |
| Chinese fine-tune | ~21 s | ~25 s |

## Disk and paths

- Runtime, state and Chinese fine-tune links use `~/.local/share/chatterbox-tts`. Override with `CHATTERBOX_TTS_HOME` or its fallback `CHATTERBOX_HOME`. The environment uses ~1.5 GB with CPU PyTorch and several GB with CUDA.
- Model weights use `~/.cache/huggingface` (override with `HF_HOME`). Each model uses ~1–3 GB. Pass a comma-separated list to `setup --models ...` to install multiple models.
