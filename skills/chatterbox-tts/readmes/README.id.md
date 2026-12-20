# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Skill tidak resmi untuk Claude Code dan Codex yang menjalankan model Chatterbox dari Resemble AI secara lokal. Buat suara dengan suara bawaan atau kloning suara dari rekaman.

## Artikel terkait

- Uji model: [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning)
- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)
- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)

## Repo terkait

| Repo | Model | Artikel uji |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

## Fitur

- Membuat suara dalam bahasa Inggris, Mandarin, dan bahasa lain.
- Menambahkan tawa, tawa kecil, atau batuk dengan Turbo.
- Memproses dialog sekaligus dengan `lines.json` dan membuat beberapa take dengan seed.
- Mengekspor audio dan membandingkan take di halaman pratinjau lokal.

## Instalasi

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

Atau minta agent Anda untuk memasangnya.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

Untuk satu proyek saja, clone ke `.claude/skills/chatterbox-tts` (Claude Code) atau `.agents/skills/chatterbox-tts` (Codex) di dalam proyek. Mulai ulang agent jika skill tidak muncul.

Membutuhkan Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), dan `ffmpeg` untuk pascaproses serta MP3/OGG.

## Penggunaan

Agent memeriksa sistem Anda dan menampilkan rencana pemasangan sebelum meminta izin untuk memasang. Untuk kloning, agent meminta rekaman yang berhak Anda gunakan.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

Codex mendukung `$` atau pemilih `/skills`.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### Atau cukup katakan

Gunakan bahasa sehari-hari di kedua agent.

```
Kloning suara saya dari me.wav dan ucapkan "Toko buka saat fajar."
Bacakan dialog ini dengan tawa kecil di tengahnya, 3 versi
Isi suara dialog NPC bahasa Inggris ini di CPU saya, dalam ogg untuk Godot
```

| Subperintah | Fungsinya |
|---|---|
| `doctor` | Pemeriksaan baca-saja untuk sistem, alat, dan yang sudah terpasang |
| `setup` | Menampilkan rencana pemasangan, lalu memasang setelah Anda setuju (default `--models nano,en`) |
| `say` | Membacakan teks dengan suara bawaan (`--model en`, `multi`, atau `zh`) |
| `clone` | Membacakan teks dengan suara hasil kloning dari rekaman Anda (`--ref`; default Nano) |

Buka `index.html` di folder output untuk mendengarkan take Anda. [File output dan opsi](../references/models.md#generation)

## Perangkat keras

Semua model berjalan di CPU Linux x86-64. Pengguna Windows dapat menjalankan skill di WSL2 (Ubuntu). GPU NVIDIA dapat memakai `setup --backend cuda`. [Waktu proses dan kebutuhan disk](../references/hardware.md)

Di macOS (Apple Silicon), semua model berjalan di GPU lewat `mps`.

## Yang tidak bisa dilakukan

- Membacakan dialog Mandarin yang bercampur bahasa Inggris dengan andal. [Hasil pengujian](../references/models.md#test-results)
- Mengikuti instruksi emosi seperti “ucapkan dengan marah”. Gunakan nada rekaman referensi atau `--exaggeration`.
- Memakai suara bawaan dengan Nano atau Turbo.
- Menyamai tempo referensi secara persis. [Panduan merekam](../references/models.md#reference-recording)
- Mengekspor tanpa watermark Perth.

## Lisensi

- File skill berlisensi [MIT](../LICENSE).
- Kode dan bobot Chatterbox berlisensi MIT dan boleh dipakai secara komersial. [Detail lisensi dan watermark](../references/license.md)

## Lainnya dari penulis

Alat AI untuk pengembangan game dalam 15 bahasa. <https://terryl.in/id/blog>
