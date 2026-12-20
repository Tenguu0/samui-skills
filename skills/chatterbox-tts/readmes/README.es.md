# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill no oficial para Claude Code y Codex que ejecuta en local los modelos Chatterbox de Resemble AI. Genera voz con una voz integrada o clona una voz a partir de una grabación.

## Artículos relacionados

- Prueba del modelo: [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning)
- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)
- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artículo de prueba |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

## Qué hace

- Genera voz en inglés, chino y otros idiomas.
- Añade risas, risitas o tos con Turbo.
- Procesa líneas por lotes con `lines.json` y genera varias tomas con seeds.
- Exporta el audio y compara las tomas en una página de vista previa local.

## Instalación

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

O pide a tu agente que lo instale.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

Para un solo proyecto, clona en `.claude/skills/chatterbox-tts` (Claude Code) o `.agents/skills/chatterbox-tts` (Codex) dentro del proyecto. Reinicia el agente si el skill no aparece.

Requiere Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/) y `ffmpeg` para el posprocesado y MP3/OGG.

## Uso

El agente revisa tu sistema y muestra el plan de instalación antes de pedir permiso para instalar. Para clonar, pide una grabación que tengas derecho a usar.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex admite `$` o el selector `/skills`.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### O simplemente dilo

Usa lenguaje normal en cualquiera de los dos agentes.

```
Clona mi voz de me.wav y di "La tienda abre al amanecer."
Lee esta línea con una risita en medio, 3 versiones
Pon voz a estas líneas de NPC en inglés con mi CPU, en ogg para Godot
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Revisa en modo solo lectura el sistema, las herramientas y lo instalado |
| `setup` | Muestra el plan de instalación e instala cuando aceptas (`--models nano,en` por defecto) |
| `say` | Lee texto con una voz integrada (`--model en`, `multi` o `zh`) |
| `clone` | Lee texto con una voz clonada de tu grabación (`--ref`; Nano por defecto) |

Abre `index.html` en la carpeta de salida para escuchar tus tomas. [Archivos de salida y opciones](../references/models.md#generation)

## Hardware

Todos los modelos funcionan en CPU Linux x86-64. En Windows puedes ejecutar el skill en WSL2 (Ubuntu). Las GPU NVIDIA pueden usar `setup --backend cuda`. [Tiempos y espacio en disco](../references/hardware.md)

En macOS (Apple Silicon), todos los modelos funcionan en la GPU con `mps`.

## Qué no puede hacer

- Leer de forma fiable líneas en chino mezcladas con inglés. [Resultados de las pruebas](../references/models.md#test-results)
- Seguir instrucciones de emoción como “dilo enfadado”. Usa el tono de la referencia o `--exaggeration`.
- Usar una voz integrada con Nano o Turbo.
- Igualar exactamente el ritmo de la referencia. [Consejos de grabación](../references/models.md#reference-recording)
- Exportar sin la marca de agua Perth.

## Licencia

- Los archivos del skill tienen [licencia MIT](../LICENSE).
- El código y los pesos de Chatterbox tienen licencia MIT y permiten uso comercial. [Detalles de licencia y marca de agua](../references/license.md)

## Más del autor

Herramientas de IA para desarrollo de videojuegos en 15 idiomas. <https://terryl.in/es/blog>
