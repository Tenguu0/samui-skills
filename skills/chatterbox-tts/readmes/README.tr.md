# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Resemble AI’ın Chatterbox modellerini yerelde çalıştıran, Claude Code ve Codex için resmî olmayan bir skill. Yerleşik bir sesle konuşma üretin ya da bir kayıttan ses klonlayın.

## İlgili yazılar

- Model testi: [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning)
- TTS yerleşik ses karşılaştırması: [Ücretsiz metin seslendirme: 12 açık kaynak TTS’de yerleşik ses](https://terryl.in/tr/blog/open-source-tts-builtin-voices)
- Ses klonlama karşılaştırması: [11 açık kaynaklı modelle ses klonlama: Türkçe ve İngilizce testi](https://terryl.in/tr/blog/open-source-tts-voice-cloning)

## İlgili depolar

| Depo | Model | Test yazısı |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS ile ses klonlama: İngilizce test sonuçları](https://terryl.in/tr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning) |

## Neler yapar

- İngilizce, Çince ve diğer dillerde konuşma üretir.
- Turbo ile gülme, kıkırdama veya öksürük ekler.
- `lines.json` ile replikleri toplu işler ve seed’lerle birden fazla kayıt üretir.
- Sesi dışa aktarır ve kayıtları yerel bir önizleme sayfasında karşılaştırır.

## Kurulum

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

Ya da agent’ınızdan kurmasını isteyin.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

Yalnızca tek bir proje için, projenin içindeki `.claude/skills/chatterbox-tts` (Claude Code) veya `.agents/skills/chatterbox-tts` (Codex) klasörüne clone edin. Skill görünmezse agent’ı yeniden başlatın.

Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/) ve son işleme ile MP3/OGG için `ffmpeg` gerekir.

## Kullanım

Agent önce sisteminizi kontrol eder ve kurulum planını gösterir, sonra kurmak için izin ister. Klonlama için kullanma hakkınız olan bir kayıt ister.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex `$` veya `/skills` seçicisini destekler.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### Ya da sadece söyleyin

İki agent’ta da günlük dille yazabilirsiniz.

```
me.wav dosyasından sesimi klonla ve "Dükkân şafakta açılır." de
Bu repliği ortasında bir kıkırdamayla oku, 3 sürüm
Bu İngilizce NPC repliklerini CPU’mda seslendir, Godot için ogg olarak
```

| Alt komut | Ne yapar |
|---|---|
| `doctor` | Sistemi, araçları ve kurulu olanları salt okunur şekilde kontrol eder |
| `setup` | Kurulum planını gösterir, onay verince kurar (varsayılan `--models nano,en`) |
| `say` | Metni yerleşik bir sesle okur (`--model en`, `multi` veya `zh`) |
| `clone` | Metni kaydınızdan klonlanan sesle okur (`--ref`; varsayılan Nano) |

Kayıtları dinlemek için çıktı klasöründeki `index.html` dosyasını açın. [Çıktı dosyaları ve seçenekler](../references/models.md#generation)

## Donanım

Tüm modeller x86-64 Linux CPU’larda çalışır. Windows kullanıcıları skill’i WSL2 (Ubuntu) içinde çalıştırabilir. NVIDIA GPU’lar `setup --backend cuda` kullanabilir. [Süreler ve disk gereksinimleri](../references/hardware.md)

macOS’ta (Apple Silicon) tüm modeller `mps` ile GPU’da çalışır.

## Yapamadıkları

- İngilizce karışık Çince replikleri güvenilir şekilde okumak. [Test sonuçları](../references/models.md#test-results)
- “Kızgın söyle” gibi duygu talimatlarına uymak. Referansın tonunu veya `--exaggeration` kullanın.
- Nano veya Turbo ile yerleşik ses kullanmak.
- Referansın hızını birebir yakalamak. [Kayıt önerileri](../references/models.md#reference-recording)
- Perth filigranı olmadan dışa aktarmak.

## Lisans

- Skill dosyaları [MIT lisanslıdır](../LICENSE).
- Chatterbox kodu ve ağırlıkları MIT lisanslıdır, ticari kullanıma uygundur. [Lisans ve filigran ayrıntıları](../references/license.md)

## Yazarın diğer içerikleri

15 dilde oyun geliştirme için yapay zekâ araçları. <https://terryl.in/tr/blog>
