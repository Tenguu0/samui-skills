# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill non officiel pour Claude Code et Codex qui exécute en local les modèles Chatterbox de Resemble AI. Générez de la voix avec une voix intégrée ou clonez une voix à partir d’un enregistrement.

## Articles liés

- Test du modèle: [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning)
- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)
- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)

## Dépôts liés

| Dépôt | Modèle | Article de test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

## Fonctionnalités

- Génère de la voix en anglais, en chinois et dans d’autres langues.
- Ajoute des rires, des petits rires ou des toux avec Turbo.
- Traite des répliques par lots avec `lines.json` et génère plusieurs prises avec des seeds.
- Exporte l’audio et compare les prises dans une page d’aperçu locale.

## Installation

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

Ou demandez à votre agent de l’installer.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

Pour un seul projet, clonez dans `.claude/skills/chatterbox-tts` (Claude Code) ou `.agents/skills/chatterbox-tts` (Codex) à l’intérieur du projet. Redémarrez l’agent si le skill n’apparaît pas.

Nécessite Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), et `ffmpeg` pour le post-traitement et le MP3/OGG.

## Utilisation

L’agent vérifie votre système et affiche le plan d’installation avant de demander à installer. Pour le clonage, il demande un enregistrement que vous avez le droit d’utiliser.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex accepte `$` ou le sélecteur `/skills`.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### Ou dites-le simplement

Parlez normalement, quel que soit l’agent.

```
Clone ma voix depuis me.wav et dis « La boutique ouvre à l’aube. »
Lis cette réplique avec un petit rire au milieu, 3 versions
Double ces répliques de PNJ en anglais sur mon CPU, en ogg pour Godot
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Vérifie en lecture seule le système, les outils et ce qui est installé |
| `setup` | Affiche le plan d’installation, puis installe après votre accord (`--models nano,en` par défaut) |
| `say` | Lit le texte avec une voix intégrée (`--model en`, `multi` ou `zh`) |
| `clone` | Lit le texte avec une voix clonée à partir de votre enregistrement (`--ref` ; Nano par défaut) |

Ouvrez `index.html` dans le dossier de sortie pour écouter vos prises. [Fichiers de sortie et options](../references/models.md#generation)

## Matériel

Tous les modèles tournent sur les CPU Linux x86-64. Sous Windows, exécutez le skill dans WSL2 (Ubuntu). Les GPU NVIDIA peuvent utiliser `setup --backend cuda`. [Temps de génération et espace disque](../references/hardware.md)

Sur macOS (Apple Silicon), tous les modèles tournent sur le GPU avec `mps`.

## Limites

- Lire de façon fiable des répliques en chinois mêlées d’anglais. [Résultats des tests](../references/models.md#test-results)
- Suivre des consignes d’émotion comme « dis-le avec colère ». Utilisez le ton de la référence ou `--exaggeration`.
- Utiliser une voix intégrée avec Nano ou Turbo.
- Reproduire exactement le débit de la référence. [Conseils d’enregistrement](../references/models.md#reference-recording)
- Exporter sans le filigrane Perth.

## Licence

- Les fichiers du skill sont sous [licence MIT](../LICENSE).
- Le code et les poids de Chatterbox sont sous licence MIT, utilisables commercialement. [Détails sur la licence et le filigrane](../references/license.md)

## Du même auteur

Des outils d’IA pour le développement de jeux, en 15 langues. <https://terryl.in/fr/blog>
