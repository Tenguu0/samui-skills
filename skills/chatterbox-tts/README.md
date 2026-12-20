# chatterbox-tts

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

An unofficial skill for Claude Code and Codex that runs Resemble AI’s Chatterbox models locally. Generate speech with a built-in voice or clone a voice from a recording.

## Hands-on tests

- Hands-on test: [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning)
- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)

## What it does

- Generate English, Chinese and other languages.
- Add laughter, chuckles or coughs with Turbo.
- Batch lines with `lines.json` and generate multiple seeded takes.
- Export audio and compare takes in a local preview page.

## Install

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

Or ask your agent to install it.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

For one project only, clone into `.claude/skills/chatterbox-tts` (Claude Code) or `.agents/skills/chatterbox-tts` (Codex) inside the project. Restart the agent if the skill does not show up.

Requires Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), and `ffmpeg` for post-processing and MP3/OGG.

## Use

The agent checks your system and shows the setup plan before asking to install. For cloning, it asks for a recording you have the right to use.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex supports `$` or the `/skills` picker.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### Or just say it

Use plain language in either agent.

```
Clone my voice from me.wav and say "The shop opens at dawn."
Read this line with a chuckle in the middle, 3 versions
Voice these English NPC lines on my CPU, as ogg for Godot
```

| Subcommand | What it does |
|---|---|
| `doctor` | Read-only check of system, tools and what is installed |
| `setup` | Shows the install plan, then installs after you agree (`--models nano,en` by default) |
| `say` | Reads text with a built-in voice (`--model en`, `multi` or `zh`) |
| `clone` | Reads text in a voice cloned from your recording (`--ref`; Nano by default) |

Open `index.html` in the output folder to listen to your takes. [Output files and options](references/models.md#generation)

## Hardware

All models run on x86-64 Linux CPUs. Windows users can run the skill in WSL2 (Ubuntu). NVIDIA GPUs can use `setup --backend cuda`. [Timings and disk requirements](references/hardware.md)

On macOS with Apple Silicon, every model runs on the GPU with `mps`.

## What it cannot do

- Reliably read Chinese lines mixed with English. [Test results](references/models.md#test-results)
- Follow emotion instructions like “say it angrily”. Use the reference’s tone or `--exaggeration`.
- Use a built-in voice with Nano or Turbo.
- Match the reference pace exactly. [Recording guidance](references/models.md#reference-recording)
- Export without the Perth watermark.

## Related repos

| Repo | Model | Test article |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning) |

## License

- Skill files are [MIT licensed](LICENSE).
- Chatterbox code and weights are MIT licensed for commercial use. [License and watermark details](references/license.md)

## More from the author

AI tools for game development in 15 languages. <https://terryl.in/en/blog>
