---
name: t3mp3st-lab
description: T3MP3ST lab-only — pentest harness multi-agent, hanya lab/CTF/target berizin tertulis
---

# T3MP3ST — lab saja (aturan lokal Zulfan 17 Des 2026)

Sumber: https://github.com/elder-plinius/T3MP3ST
Pin commit: `29824d5625ede419ac8cdae418c8f4c72c6270f7`
Clone referensi: `~/workspace/research_notes/t3mp3st-lab/T3MP3ST/` (baca saja)
Lisensi: AGPL-3.0-or-later (LICENSE + package.json). Modifikasi/hosting untuk pihak lain wajib patuhi copyleft AGPL.

## Batas keras
- HANYA lab sendiri, CTF, staging milik sendiri, atau target dengan izin tertulis (scope, jendela waktu, teknik terlarang, kontak darurat).
- DILARANG target produksi orang lain, bug bounty tanpa scope tertulis yang mengizinkan tool otonom, DoS, persistence, exfiltrasi data nyata.
- Ghost/Opsec/Exfiltrator MATI default. Untuk kerja sah wajib atribusi, logging, audit trail — bukan menyembunyikan identitas.
- Mulai Recon + Scanner + Analyst read-only. Exploiter/Infiltrator hanya reproduksi terbatas sesudah approval manusia per langkah.
- Jangan install dependensi / jalankan script repo tanpa audit commit pin ini dulu. Dependensi berat: playwright, express, MCP SDK, tree-sitter. Node >=22.19.
- API key/model lewat Secure Vault/env, jangan tempel di chat/log. Konteks target bisa terkirim ke provider model cloud — redaksi rahasia.
- Temuan wajib reproduksi manual; benchmark bukan bukti aman.
- Sandbox terisolasi, tanpa kredensial produksi, egress dibatasi, budget token + rate limit ditetapkan sebelum jalan.

## Status pasang 17 Des 2026
Clone shallow pin commit selesai, audit LICENSE/package.json/THIRD-PARTY selesai plain-read. Dependensi TIDAK diinstall, eksploitasi TIDAK dijalankan.
