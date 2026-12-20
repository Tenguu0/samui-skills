# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Một skill không chính thức cho Claude Code và Codex, chạy các mô hình Chatterbox của Resemble AI ngay trên máy. Tạo giọng nói bằng giọng có sẵn hoặc nhân bản giọng từ một bản ghi âm.

## Bài viết liên quan

- Thử nghiệm mô hình: [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning)
- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)
- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)

## Repo liên quan

| Repo | Mô hình | Bài thử nghiệm |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

## Tính năng

- Tạo giọng nói tiếng Anh, tiếng Trung và các ngôn ngữ khác.
- Thêm tiếng cười, cười khúc khích hoặc tiếng ho với Turbo.
- Xử lý hàng loạt câu thoại bằng `lines.json` và tạo nhiều bản với các seed.
- Xuất âm thanh và so sánh các bản trên trang xem trước cục bộ.

## Cài đặt

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

Hoặc nhờ agent cài giúp.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

Nếu chỉ dùng cho một dự án, clone vào `.claude/skills/chatterbox-tts` (Claude Code) hoặc `.agents/skills/chatterbox-tts` (Codex) trong dự án. Khởi động lại agent nếu không thấy skill.

Cần Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/) và `ffmpeg` để hậu kỳ và xuất MP3/OGG.

## Cách dùng

Agent kiểm tra hệ thống và hiển thị kế hoạch cài đặt trước khi xin phép cài. Khi nhân bản giọng, agent sẽ hỏi bản ghi âm mà bạn có quyền sử dụng.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex hỗ trợ `$` hoặc bộ chọn `/skills`.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### Hoặc cứ nói thẳng

Dùng ngôn ngữ thường ngày với cả hai agent.

```
Nhân bản giọng tôi từ me.wav và nói "Cửa hàng mở cửa lúc bình minh."
Đọc câu thoại này với một tiếng cười khúc khích ở giữa, 3 phiên bản
Lồng tiếng các câu thoại NPC tiếng Anh này trên CPU của tôi, xuất ogg cho Godot
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra chỉ đọc hệ thống, công cụ và những gì đã cài |
| `setup` | Hiển thị kế hoạch cài đặt, cài sau khi bạn đồng ý (mặc định `--models nano,en`) |
| `say` | Đọc văn bản bằng giọng có sẵn (`--model en`, `multi` hoặc `zh`) |
| `clone` | Đọc văn bản bằng giọng nhân bản từ bản ghi âm của bạn (`--ref`; mặc định Nano) |

Mở `index.html` trong thư mục đầu ra để nghe các bản. [Tệp đầu ra và tùy chọn](../references/models.md#generation)

## Phần cứng

Mọi mô hình đều chạy trên CPU Linux x86-64. Người dùng Windows có thể chạy skill trong WSL2 (Ubuntu). GPU NVIDIA có thể dùng `setup --backend cuda`. [Thời gian xử lý và dung lượng đĩa](../references/hardware.md)

Trên macOS (Apple Silicon), mọi mô hình đều chạy trên GPU với `mps`.

## Những gì không làm được

- Đọc ổn định câu tiếng Trung lẫn tiếng Anh. [Kết quả kiểm thử](../references/models.md#test-results)
- Làm theo chỉ dẫn cảm xúc như “nói một cách tức giận”. Hãy dùng sắc thái của bản tham chiếu hoặc `--exaggeration`.
- Dùng giọng có sẵn với Nano hoặc Turbo.
- Khớp chính xác tốc độ nói của bản tham chiếu. [Hướng dẫn ghi âm](../references/models.md#reference-recording)
- Xuất mà không có watermark Perth.

## Giấy phép

- Các tệp skill dùng [giấy phép MIT](../LICENSE).
- Mã nguồn và trọng số Chatterbox dùng giấy phép MIT, được phép dùng thương mại. [Chi tiết giấy phép và watermark](../references/license.md)

## Thêm từ tác giả

Công cụ AI cho phát triển game bằng 15 ngôn ngữ. <https://terryl.in/vi/blog>
