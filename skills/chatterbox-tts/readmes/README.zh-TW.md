# chatterbox-tts

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 與 Codex skill，在本機執行 Resemble AI 的 Chatterbox 模型。可以用內建聲音產生語音，也能從錄音複製聲音。

## 相關文章

- 模型實測：[Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning)
- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)
- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)

## 相關 repo

| Repo | 模型 | 實測文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

## 功能

- 產生英文、中文和其他語言的語音。
- 用 Turbo 加入笑聲、輕笑或咳嗽聲。
- 用 `lines.json` 批次處理台詞，並用不同 seed 產生多個版本。
- 匯出音訊，並在本機預覽頁面比較各個版本。

## 安裝

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

或者請你的 agent 幫你安裝。

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

只想裝在單一專案時，clone 到專案裡的 `.claude/skills/chatterbox-tts`（Claude Code）或 `.agents/skills/chatterbox-tts`（Codex）。看不到 skill 時，請重新啟動 agent。

需要 Python 3.9+、`git`、[`uv`](https://docs.astral.sh/uv/)，後製和輸出 MP3/OGG 需要 `ffmpeg`。

## 使用

agent 會先檢查你的系統並列出安裝計畫，再詢問是否安裝。複製聲音時，它會請你提供一段你有權使用的錄音。

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex 可以用 `$` 或 `/skills` 選單。

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### 或者直接說

兩種 agent 都能用一般的話下指令。

```
用 me.wav 複製我的聲音，然後說「商店天亮就開門。」
唸這句台詞，中間加一聲輕笑，做 3 個版本
在我的 CPU 上幫這些英文 NPC 台詞配音，輸出 Godot 用的 ogg
```

| 子指令 | 功能 |
|---|---|
| `doctor` | 唯讀檢查系統、工具和已安裝的項目 |
| `setup` | 先顯示安裝計畫，你同意後才安裝（預設 `--models nano,en`） |
| `say` | 用內建聲音朗讀文字（`--model en`、`multi` 或 `zh`） |
| `clone` | 用從你的錄音複製的聲音朗讀文字（`--ref`；預設 Nano） |

在輸出資料夾開啟 `index.html` 就能試聽各個版本。[輸出檔案與選項](../references/models.md#generation)

## 硬體

所有模型都能在 x86-64 Linux CPU 上執行。Windows 使用者可以在 WSL2（Ubuntu）裡執行這個 skill。NVIDIA GPU 可以用 `setup --backend cuda`。[執行時間與磁碟需求](../references/hardware.md)

macOS（Apple Silicon）用 `mps` 在 GPU 上執行所有模型。

## 做不到的事

- 穩定朗讀夾雜英文的中文台詞。[測試結果](../references/models.md#test-results)
- 照「生氣地說」這類情緒指令發音。請改用參考錄音的語氣或 `--exaggeration`。
- 在 Nano 或 Turbo 使用內建聲音。
- 完全跟上參考錄音的語速。[錄音建議](../references/models.md#reference-recording)
- 匯出不含 Perth 浮水印的音訊。

## 授權

- Skill 檔案採用 [MIT 授權](../LICENSE)。
- Chatterbox 的程式碼和權重採用 MIT 授權，可以商用。[授權與浮水印說明](../references/license.md)

## 作者的其他內容

15 種語言的遊戲開發 AI 工具。<https://terryl.in/zh-tw/blog>
