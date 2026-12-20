# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Resemble AI の Chatterbox モデルをローカルで動かす、Claude Code と Codex 向けの非公式 skill です。内蔵ボイスで音声を生成したり、録音から声をクローンしたりできます。

## 関連記事

- モデル実測：[Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning)
- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)
- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)

## 関連リポジトリ

| リポジトリ | モデル | 実測記事 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

## できること

- 英語、中国語などの音声を生成。
- Turbo で笑い声、含み笑い、咳を追加。
- `lines.json` でセリフをまとめて処理し、seed を変えて複数テイクを生成。
- 音声を書き出し、ローカルのプレビューページでテイクを聴き比べ。

## インストール

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

agent にインストールを頼むこともできます。

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

特定のプロジェクトだけで使う場合は、プロジェクト内の `.claude/skills/chatterbox-tts`（Claude Code）または `.agents/skills/chatterbox-tts`（Codex）に clone します。skill が表示されない場合は agent を再起動してください。

Python 3.9+、`git`、[`uv`](https://docs.astral.sh/uv/) が必要です。後処理と MP3/OGG 出力には `ffmpeg` が必要です。

## 使い方

agent はまずシステムを確認し、セットアップ計画を見せてからインストールの許可を求めます。クローンでは、使用権のある録音を求められます。

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex では `$` または `/skills` ピッカーを使います。

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### 普通に話しかけるだけでも OK

どちらの agent でも普段の言葉で指示できます。

```
me.wav から私の声をクローンして「店は夜明けに開く。」と言わせて
このセリフを途中で含み笑いを入れて読んで、3 バージョン
この英語の NPC セリフを CPU で音声にして、Godot 用に ogg で
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | システム、ツール、インストール済みの内容を読み取り専用でチェック |
| `setup` | インストール計画を表示し、同意後にインストール（デフォルトは `--models nano,en`） |
| `say` | 内蔵ボイスでテキストを読み上げ（`--model en`、`multi`、`zh`） |
| `clone` | 録音からクローンした声でテキストを読み上げ（`--ref`、デフォルトは Nano） |

出力フォルダの `index.html` を開くとテイクを聴けます。[出力ファイルとオプション](../references/models.md#generation)

## ハードウェア

すべてのモデルが x86-64 Linux の CPU で動きます。Windows では WSL2（Ubuntu）で skill を実行できます。NVIDIA GPU では `setup --backend cuda` を使えます。[処理時間とディスク容量](../references/hardware.md)

macOS（Apple Silicon）では `mps` ですべてのモデルが GPU で動きます。

## できないこと

- 英語が混じった中国語のセリフを安定して読むこと。[テスト結果](../references/models.md#test-results)
- 「怒って言って」のような感情の指示に従うこと。リファレンスのトーンか `--exaggeration` を使ってください。
- Nano や Turbo で内蔵ボイスを使うこと。
- リファレンスの話す速さに正確に合わせること。[録音のコツ](../references/models.md#reference-recording)
- Perth ウォーターマークなしで書き出すこと。

## ライセンス

- skill のファイルは [MIT ライセンス](../LICENSE)です。
- Chatterbox のコードと重みは MIT ライセンスで、商用利用できます。[ライセンスとウォーターマークの詳細](../references/license.md)

## 作者の関連コンテンツ

15 言語で読めるゲーム開発向け AI ツール。<https://terryl.in/ja/blog>
