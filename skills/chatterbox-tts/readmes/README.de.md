# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Ein inoffizieller Skill für Claude Code und Codex, der die Chatterbox-Modelle von Resemble AI lokal ausführt. Erzeuge Sprache mit einer eingebauten Stimme oder klone eine Stimme aus einer Aufnahme.

## Verwandte Artikel

- Praxistest: [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning)
- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)
- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)

## Verwandte Repos

| Repo | Modell | Testartikel |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

## Funktionen

- Erzeugt Sprache auf Englisch, Chinesisch und in weiteren Sprachen.
- Fügt mit Turbo Lachen, Kichern oder Husten ein.
- Verarbeitet Zeilen gebündelt mit `lines.json` und erzeugt mehrere Takes mit Seeds.
- Exportiert Audio und vergleicht Takes auf einer lokalen Vorschauseite.

## Installation

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

Oder bitte deinen Agent, ihn zu installieren.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

Für nur ein Projekt klonst du in `.claude/skills/chatterbox-tts` (Claude Code) oder `.agents/skills/chatterbox-tts` (Codex) innerhalb des Projekts. Starte den Agent neu, wenn der Skill nicht erscheint.

Benötigt Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/) und `ffmpeg` für Nachbearbeitung und MP3/OGG.

## Verwendung

Der Agent prüft dein System und zeigt den Installationsplan, bevor er um Erlaubnis fragt. Beim Klonen fragt er nach einer Aufnahme, die du verwenden darfst.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex unterstützt `$` oder die `/skills`-Auswahl.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### Oder sag es einfach

In beiden Agents funktioniert normale Sprache.

```
Klone meine Stimme aus me.wav und sag „Der Laden öffnet im Morgengrauen.“
Lies diese Zeile mit einem Kichern in der Mitte, 3 Versionen
Vertone diese englischen NPC-Zeilen auf meiner CPU, als ogg für Godot
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft System, Tools und Installiertes, ohne etwas zu ändern |
| `setup` | Zeigt den Installationsplan und installiert nach deiner Zustimmung (standardmäßig `--models nano,en`) |
| `say` | Liest Text mit einer eingebauten Stimme (`--model en`, `multi` oder `zh`) |
| `clone` | Liest Text mit einer aus deiner Aufnahme geklonten Stimme (`--ref`; standardmäßig Nano) |

Öffne `index.html` im Ausgabeordner, um deine Takes anzuhören. [Ausgabedateien und Optionen](../references/models.md#generation)

## Hardware

Alle Modelle laufen auf x86-64-Linux-CPUs. Unter Windows läuft der Skill in WSL2 (Ubuntu). NVIDIA-GPUs können `setup --backend cuda` nutzen. [Laufzeiten und Speicherbedarf](../references/hardware.md)

Unter macOS (Apple Silicon) laufen alle Modelle mit `mps` auf der GPU.

## Was es nicht kann

- Chinesische Zeilen mit eingestreutem Englisch zuverlässig lesen. [Testergebnisse](../references/models.md#test-results)
- Emotionsanweisungen wie „sag es wütend“ befolgen. Nutze den Ton der Referenz oder `--exaggeration`.
- Eine eingebaute Stimme mit Nano oder Turbo verwenden.
- Das Tempo der Referenz exakt treffen. [Tipps zur Aufnahme](../references/models.md#reference-recording)
- Ohne das Perth-Wasserzeichen exportieren.

## Lizenz

- Die Skill-Dateien stehen unter der [MIT-Lizenz](../LICENSE).
- Code und Gewichte von Chatterbox stehen unter der MIT-Lizenz und sind kommerziell nutzbar. [Details zu Lizenz und Wasserzeichen](../references/license.md)

## Mehr vom Autor

KI-Tools für die Spieleentwicklung in 15 Sprachen. <https://terryl.in/de/blog>
