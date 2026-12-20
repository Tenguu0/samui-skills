# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Resemble AI의 Chatterbox 모델을 로컬에서 실행하는 Claude Code 및 Codex용 비공식 skill입니다. 내장 음성으로 음성을 생성하거나 녹음에서 목소리를 복제할 수 있습니다.

## 관련 글

- 모델 실측: [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning)
- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)
- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)

## 관련 저장소

| 저장소 | 모델 | 실측 글 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

## 기능

- 영어, 중국어 등 여러 언어로 음성을 생성합니다.
- Turbo로 웃음, 킥킥거림, 기침 소리를 넣습니다.
- `lines.json`으로 대사를 일괄 처리하고 seed를 달리해 여러 테이크를 만듭니다.
- 오디오를 내보내고 로컬 미리보기 페이지에서 테이크를 비교합니다.

## 설치

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

agent에게 설치를 요청해도 됩니다.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

한 프로젝트에서만 쓰려면 프로젝트 안의 `.claude/skills/chatterbox-tts`(Claude Code) 또는 `.agents/skills/chatterbox-tts`(Codex)에 clone하세요. skill이 보이지 않으면 agent를 다시 시작하세요.

Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/)가 필요하고, 후처리와 MP3/OGG 출력에는 `ffmpeg`가 필요합니다.

## 사용법

agent가 먼저 시스템을 확인하고 설치 계획을 보여준 뒤 설치 여부를 묻습니다. 복제할 때는 사용 권한이 있는 녹음을 요청합니다.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex에서는 `$` 또는 `/skills` 선택기를 씁니다.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### 그냥 말로 해도 됩니다

두 agent 모두 평소 말투로 요청할 수 있습니다.

```
me.wav로 내 목소리를 복제해서 "가게는 새벽에 문을 엽니다."라고 말해 줘
이 대사를 중간에 킥킥 웃음을 넣어서 읽어 줘, 3가지 버전으로
이 영어 NPC 대사를 내 CPU로 녹음해 줘, Godot용 ogg로
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 시스템, 도구, 설치된 항목을 읽기 전용으로 점검 |
| `setup` | 설치 계획을 보여주고 동의하면 설치(기본값 `--models nano,en`) |
| `say` | 내장 음성으로 텍스트 읽기(`--model en`, `multi` 또는 `zh`) |
| `clone` | 녹음에서 복제한 목소리로 텍스트 읽기(`--ref`, 기본값 Nano) |

출력 폴더의 `index.html`을 열어 테이크를 들어 보세요. [출력 파일과 옵션](../references/models.md#generation)

## 하드웨어

모든 모델이 x86-64 Linux CPU에서 실행됩니다. Windows 사용자는 WSL2(Ubuntu)에서 skill을 실행할 수 있습니다. NVIDIA GPU는 `setup --backend cuda`를 쓸 수 있습니다. [소요 시간과 디스크 요구 사항](../references/hardware.md)

macOS(Apple Silicon)에서는 `mps`로 모든 모델이 GPU에서 실행됩니다.

## 할 수 없는 것

- 영어가 섞인 중국어 대사를 안정적으로 읽기. [테스트 결과](../references/models.md#test-results)
- "화난 듯이 말해" 같은 감정 지시 따르기. 레퍼런스의 톤이나 `--exaggeration`을 쓰세요.
- Nano나 Turbo에서 내장 음성 쓰기.
- 레퍼런스의 말 속도를 정확히 맞추기. [녹음 가이드](../references/models.md#reference-recording)
- Perth 워터마크 없이 내보내기.

## 라이선스

- skill 파일은 [MIT 라이선스](../LICENSE)입니다.
- Chatterbox 코드와 가중치는 MIT 라이선스로 상업적 이용이 가능합니다. [라이선스와 워터마크 안내](../references/license.md)

## 작성자의 다른 글

15개 언어로 읽는 게임 개발용 AI 도구. <https://terryl.in/ko/blog>
