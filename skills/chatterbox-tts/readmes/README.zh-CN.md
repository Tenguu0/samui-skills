# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 和 Codex skill，在本地运行 Resemble AI 的 Chatterbox 模型。可以用内置音色生成语音，也能从录音克隆声音。

## 相关文章

- 模型实测：[Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning)
- TTS 内置声音比较：[免费文字转语音：12 款开源 TTS 内置音色对比](https://terryl.in/zh-cn/blog/open-source-tts-builtin-voices)
- 声音克隆比较：[AI 声音克隆实测：11 款开源 TTS 的声音相似度和错字率](https://terryl.in/zh-cn/blog/open-source-tts-voice-cloning)

## 相关 repo

| Repo | 模型 | 实测文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 实测：智谱开源 AI声音克隆，免费可商用](https://terryl.in/zh-cn/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 实测：B 站开源 AI 声音克隆，免费可商用](https://terryl.in/zh-cn/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning) |

## 功能

- 生成英语、中文和其他语言的语音。
- 用 Turbo 加入笑声、轻笑或咳嗽声。
- 用 `lines.json` 批量处理台词，并用不同 seed 生成多个版本。
- 导出音频，并在本地预览页面对比各个版本。

## 安装

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

也可以让你的 agent 帮你安装。

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

只想装在单个项目里时，clone 到项目中的 `.claude/skills/chatterbox-tts`（Claude Code）或 `.agents/skills/chatterbox-tts`（Codex）。看不到 skill 时，请重启 agent。

需要 Python 3.9+、`git`、[`uv`](https://docs.astral.sh/uv/)，后期处理和输出 MP3/OGG 需要 `ffmpeg`。

## 使用

agent 会先检查你的系统并列出安装计划，再询问是否安装。克隆声音时，它会请你提供一段你有权使用的录音。

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex 支持 `$` 或 `/skills` 选择器。

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### 或者直接说

两种 agent 都能用日常语言下指令。

```
用 me.wav 克隆我的声音，然后说"商店天亮就开门。"
读这句台词，中间加一声轻笑，做 3 个版本
在我的 CPU 上给这些英文 NPC 台词配音，输出 Godot 用的 ogg
```

| 子命令 | 功能 |
|---|---|
| `doctor` | 只读检查系统、工具和已安装的内容 |
| `setup` | 先显示安装计划，你同意后再安装（默认 `--models nano,en`） |
| `say` | 用内置音色朗读文本（`--model en`、`multi` 或 `zh`） |
| `clone` | 用从你的录音克隆的声音朗读文本（`--ref`；默认 Nano） |

在输出文件夹中打开 `index.html` 即可试听各个版本。[输出文件和选项](../references/models.md#generation)

## 硬件

所有模型都能在 x86-64 Linux CPU 上运行。Windows 用户可以在 WSL2（Ubuntu）中运行这个 skill。NVIDIA GPU 可以用 `setup --backend cuda`。[耗时和磁盘需求](../references/hardware.md)

macOS（Apple Silicon）通过 `mps` 在 GPU 上运行所有模型。

## 做不到的事

- 稳定朗读夹杂英文的中文台词。[测试结果](../references/models.md#test-results)
- 按"生气地说"这类情绪指令发音。请改用参考录音的语气或 `--exaggeration`。
- 在 Nano 或 Turbo 中使用内置音色。
- 完全匹配参考录音的语速。[录音建议](../references/models.md#reference-recording)
- 导出不带 Perth 水印的音频。

## 许可证

- Skill 文件采用 [MIT 许可证](../LICENSE)。
- Chatterbox 的代码和权重采用 MIT 许可证，可以商用。[许可证和水印说明](../references/license.md)

## 作者的更多内容

15 种语言的游戏开发 AI 工具。<https://terryl.in/zh-cn/blog>
