# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Um skill não oficial para Claude Code e Codex que roda localmente os modelos Chatterbox da Resemble AI. Gere fala com uma voz embutida ou clone uma voz a partir de uma gravação.

## Artigos relacionados

- Teste do modelo: [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning)
- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)
- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artigo de teste |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

## O que faz

- Gera fala em inglês, chinês e outros idiomas.
- Adiciona risadas, risinhos ou tosse com o Turbo.
- Processa falas em lote com `lines.json` e gera várias tomadas com seeds.
- Exporta o áudio e compara as tomadas em uma página de prévia local.

## Instalação

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

Ou peça ao seu agente para instalar.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

Para um único projeto, clone em `.claude/skills/chatterbox-tts` (Claude Code) ou `.agents/skills/chatterbox-tts` (Codex) dentro do projeto. Reinicie o agente se o skill não aparecer.

Requer Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/) e `ffmpeg` para pós-processamento e MP3/OGG.

## Uso

O agente verifica seu sistema e mostra o plano de instalação antes de pedir para instalar. Para clonar, ele pede uma gravação que você tenha direito de usar.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

O Codex aceita `$` ou o seletor `/skills`.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### Ou só fale

Use linguagem comum em qualquer um dos agentes.

```
Clone minha voz de me.wav e diga "A loja abre ao amanhecer."
Leia esta fala com um risinho no meio, 3 versões
Dê voz a estas falas de NPC em inglês na minha CPU, em ogg para o Godot
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica, só leitura, o sistema, as ferramentas e o que está instalado |
| `setup` | Mostra o plano de instalação e instala depois que você concorda (`--models nano,en` por padrão) |
| `say` | Lê o texto com uma voz embutida (`--model en`, `multi` ou `zh`) |
| `clone` | Lê o texto com uma voz clonada da sua gravação (`--ref`; Nano por padrão) |

Abra `index.html` na pasta de saída para ouvir as tomadas. [Arquivos de saída e opções](../references/models.md#generation)

## Hardware

Todos os modelos rodam em CPUs Linux x86-64. No Windows, rode o skill no WSL2 (Ubuntu). GPUs NVIDIA podem usar `setup --backend cuda`. [Tempos e espaço em disco](../references/hardware.md)

No macOS (Apple Silicon), todos os modelos rodam na GPU com `mps`.

## O que não faz

- Ler com confiabilidade falas em chinês misturadas com inglês. [Resultados dos testes](../references/models.md#test-results)
- Seguir instruções de emoção como “diga com raiva”. Use o tom da referência ou `--exaggeration`.
- Usar uma voz embutida com Nano ou Turbo.
- Reproduzir exatamente o ritmo da referência. [Dicas de gravação](../references/models.md#reference-recording)
- Exportar sem a marca d’água Perth.

## Licença

- Os arquivos do skill estão sob a [licença MIT](../LICENSE).
- O código e os pesos do Chatterbox estão sob a licença MIT e podem ser usados comercialmente. [Detalhes da licença e da marca d’água](../references/license.md)

## Mais do autor

Ferramentas de IA para desenvolvimento de jogos em 15 idiomas. <https://terryl.in/pt/blog>
