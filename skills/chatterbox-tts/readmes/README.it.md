# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Uno skill non ufficiale per Claude Code e Codex che esegue in locale i modelli Chatterbox di Resemble AI. Genera parlato con una voce integrata o clona una voce da una registrazione.

## Articoli correlati

- Test del modello: [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning)
- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)
- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)

## Repo correlati

| Repo | Modello | Articolo di test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

## Cosa fa

- Genera parlato in inglese, cinese e altre lingue.
- Aggiunge risate, risatine o colpi di tosse con Turbo.
- Elabora battute in blocco con `lines.json` e genera più take con seed.
- Esporta l’audio e confronta le take in una pagina di anteprima locale.

## Installazione

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

Oppure chiedi al tuo agente di installarlo.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

Per un solo progetto, clona in `.claude/skills/chatterbox-tts` (Claude Code) o `.agents/skills/chatterbox-tts` (Codex) dentro il progetto. Riavvia l’agente se lo skill non compare.

Richiede Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/) e `ffmpeg` per la post-elaborazione e MP3/OGG.

## Uso

L’agente controlla il sistema e mostra il piano di installazione prima di chiedere di installare. Per la clonazione chiede una registrazione che hai il diritto di usare.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex supporta `$` o il selettore `/skills`.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### Oppure dillo e basta

Usa il linguaggio normale con entrambi gli agenti.

```
Clona la mia voce da me.wav e di' "Il negozio apre all'alba."
Leggi questa battuta con una risatina a metà, 3 versioni
Doppia queste battute NPC in inglese sulla mia CPU, in ogg per Godot
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controllo in sola lettura di sistema, strumenti e componenti installati |
| `setup` | Mostra il piano di installazione e installa dopo il tuo consenso (`--models nano,en` di default) |
| `say` | Legge il testo con una voce integrata (`--model en`, `multi` o `zh`) |
| `clone` | Legge il testo con una voce clonata dalla tua registrazione (`--ref`; Nano di default) |

Apri `index.html` nella cartella di output per ascoltare le take. [File di output e opzioni](../references/models.md#generation)

## Hardware

Tutti i modelli girano su CPU Linux x86-64. Su Windows puoi eseguire lo skill in WSL2 (Ubuntu). Le GPU NVIDIA possono usare `setup --backend cuda`. [Tempi e spazio su disco](../references/hardware.md)

Su macOS (Apple Silicon) tutti i modelli girano sulla GPU con `mps`.

## Cosa non fa

- Leggere in modo affidabile battute in cinese mescolate con l’inglese. [Risultati dei test](../references/models.md#test-results)
- Seguire istruzioni sull’emozione come “dillo arrabbiato”. Usa il tono del riferimento o `--exaggeration`.
- Usare una voce integrata con Nano o Turbo.
- Riprodurre esattamente il ritmo del riferimento. [Consigli per la registrazione](../references/models.md#reference-recording)
- Esportare senza la filigrana Perth.

## Licenza

- I file dello skill sono rilasciati con [licenza MIT](../LICENSE).
- Codice e pesi di Chatterbox sono con licenza MIT, utilizzabili anche a scopo commerciale. [Dettagli su licenza e filigrana](../references/license.md)

## Altro dall’autore

Strumenti di IA per lo sviluppo di videogiochi in 15 lingue. <https://terryl.in/it/blog>
