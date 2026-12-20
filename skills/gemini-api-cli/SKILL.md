# Gemini API CLI — saringan Zulfan (20 Des 2026)

Sumber: postingan @2363yzzy 19 Des 2026. Repo resmi terverifikasi:
`google-gemini/gemini-api-cli` (https://github.com/google-gemini/gemini-api-cli),
organisasi google-gemini, Apache-2.0, Copyright Google LLC, binary Go
`gemini-api`, status **beta** (breaking change antar rilis; pin versi).
Bukan Gemini CLI (agen interaktif); ini jembatan shell ke Gemini API.

## Putusan saringan: LOLOS BERSYARAT, TIDAK DI-INSTALL
- Resmi + lisensi bersih, tapi CLI minta API key lewat env
  `GEMINI_API_KEY`, OS keychain, atau fallback
  `~/.config/gemini-api/config.yaml`. Itu bertabrakan aturan kita:
  key hanya di Secure Vault/connector, tidak di chat/env/file biasa/log.
- Install resmi `curl ... | bash` DILARANG di sini. Bila suatu hari
  dipakai: unduh arsip rilis terpin dari GitHub Releases, verifikasi
  checksum, taruh di workspace, jangan pipe ke shell.
- Belum ada jalur aman menyuntikkan key Vault ke binary ini, jadi
  jangan install/jalankan sampai ada connector/helper resmi Muse
  untuknya. Skill ini dokumentasi keputusan, bukan izin install.

## Gratis vs berbayar (jujur)
- Free tier AI Studio: teks model tertentu saja (README: pakai
  `-m gemini-4-hydrogen`; default `gemini-4-neon` berbayar).
- **Image, video, music butuh Paid API key** (README eksplisit).
  Klaim postingan soal gambar/video/musik gratis itu menyesatkan.
- Kuota free per project (bukan per key), reset tengah malam Pacific,
  angka berubah-ubah; cek AI Studio rate-limit. Key kedua tidak
  menambah kuota. Free tier: prompt/respons bisa dipakai Google
  untuk training — non-sensitif saja, tanpa secret/wallet/data pribadi.

## Nilai tambah vs gateway Gemini yang sudah terhubung
Connector `custom.gemini` yang jalan sekarang hanya chat completion
OpenAI-compatible. CLI ini secara teori menambah: analyze PDF/gambar/
audio/video/YouTube, transcribe, decide, files API, managed agent/
deep research latar, TTS. Tapi yang gratis praktis hanya teks;
media berbayar. Jadi nilai tambah nyata hari ini kecil, dan terblokir
soal key. Untuk teks pakai connector yang ada:
```sh
python3 ~/workspace/custom-connectors/custom.gemini/bin/gemini.py models
python3 ~/workspace/custom-connectors/custom.gemini/bin/gemini.py ask --model gemini-3.5-flash --prompt "<teks non-sensitif>"
```

## Aturan pakai bila nanti dibuka lagi
1. Keputusan eksplisit Zulfan + jalur key aman (Secure Vault/connector)
   dulu; tidak ada key di chat, env, config.yaml, atau argumen CLI.
2. Pin rilis + checksum; `--dry-run` sebelum panggilan nyata;
   `--help`/`--usage`/`--schema` untuk discovery.
3. Hanya model free tier kecuali Zulfan setuju berbayar per tugas;
   429 = berhenti, jangan retry loop.
4. Non-sensitif saja. Laporkan model + kuota yang benar-benar kepakai.
