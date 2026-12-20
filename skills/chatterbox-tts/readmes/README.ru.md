# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Неофициальный skill для Claude Code и Codex, который запускает модели Chatterbox от Resemble AI локально. Генерирует речь встроенным голосом или клонирует голос по записи.

## Статьи по теме

- Тест модели: [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning)
- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)
- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)

## Связанные репозитории

| Репозиторий | Модель | Статья с тестом |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

## Возможности

- Генерация речи на английском, китайском и других языках.
- Смех, смешки и кашель с помощью Turbo.
- Пакетная обработка реплик через `lines.json` и несколько дублей с разными seed.
- Экспорт аудио и сравнение дублей на локальной странице предпросмотра.

## Установка

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

Или попросите агента установить его.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

Чтобы установить только для одного проекта, клонируйте в `.claude/skills/chatterbox-tts` (Claude Code) или `.agents/skills/chatterbox-tts` (Codex) внутри проекта. Если skill не появился, перезапустите агента.

Нужны Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/) и `ffmpeg` для постобработки и MP3/OGG.

## Использование

Агент проверяет систему и показывает план установки, прежде чем спросить разрешение. Для клонирования он попросит запись, которую вы вправе использовать.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

В Codex используйте `$` или меню `/skills`.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### Или просто скажите

В обоих агентах можно писать обычным языком.

```
Клонируй мой голос из me.wav и скажи «Лавка открывается на рассвете.»
Прочитай эту реплику со смешком посередине, 3 версии
Озвучь эти английские реплики NPC на моём CPU, в ogg для Godot
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Только читает: проверяет систему, инструменты и установленное |
| `setup` | Показывает план установки и устанавливает после согласия (по умолчанию `--models nano,en`) |
| `say` | Читает текст встроенным голосом (`--model en`, `multi` или `zh`) |
| `clone` | Читает текст голосом, клонированным из вашей записи (`--ref`; по умолчанию Nano) |

Откройте `index.html` в папке вывода, чтобы прослушать дубли. [Выходные файлы и параметры](../references/models.md#generation)

## Оборудование

Все модели работают на CPU x86-64 под Linux. В Windows skill можно запустить в WSL2 (Ubuntu). Для GPU NVIDIA есть `setup --backend cuda`. [Время генерации и место на диске](../references/hardware.md)

На macOS (Apple Silicon) все модели работают на GPU через `mps`.

## Чего он не умеет

- Надёжно читать китайские реплики со вставками на английском. [Результаты тестов](../references/models.md#test-results)
- Следовать указаниям об эмоции вроде «скажи сердито». Используйте тон референса или `--exaggeration`.
- Использовать встроенный голос с Nano или Turbo.
- Точно повторять темп референса. [Советы по записи](../references/models.md#reference-recording)
- Экспортировать без водяного знака Perth.

## Лицензия

- Файлы skill распространяются по [лицензии MIT](../LICENSE).
- Код и веса Chatterbox распространяются по лицензии MIT и подходят для коммерческого использования. [Подробности о лицензии и водяном знаке](../references/license.md)

## Ещё от автора

ИИ-инструменты для разработки игр на 15 языках. <https://terryl.in/ru/blog>
