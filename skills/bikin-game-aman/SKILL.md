---
name: bikin-game-aman
description: "WAJIB dipakai tiap bikin/revisi/QC game Zulfan (Hollow Crown, EMBERLINE, game baru, make.fun game, RUN/jam). Router aman 16 repo thread AKhomssi 17 Des 2026: pilih engine/skill/tool yang benar, audit lisensi+script sebelum install, pin versi, tool sungguhan bukan editan sendiri, QC bukti screenshot/video di HP. Jangan install semua, jangan MCP/npx latest, jangan API berbayar tanpa izin."
---

# Bikin Game Aman — router game Zulfan (aturan lokal 17 Des 2026)

Sumber: thread https://x.com/AKhomssi/status/2133255334353309738
(16 GitHub repos game-dev studio), dibaca muse-xkit read-only
(channel=fxembed-conversation-thread), diaudit 17 Des 2026.
Katalog audit lengkap: `references/katalog-16-repo.md`.
Clone referensi pin commit (baca saja, script TIDAK dijalankan):
`~/workspace/research_notes/akhomssi-game-repos/`

Perintah Zulfan: "jadiin skill, instal terus pake tiap saat bikin game".
Artinya skill ini dibuka di awal SETIAP tugas game, lalu engine/skill
spesifik di bawah dipilih 2–3 saja yang relevan — bukan semuanya.

## Urutan wajib tiap bikin game

1. **Riset dulu.** Referensi game sekelas + layar/elemen yang mau dibuat,
   sebelum kode/aset. Hollow Crown: `epic-seven-reference` +
   scan referensi berkala. Game lain: referensi genre yang sama.
2. **Pilih jalur engine dari tabel router** di bawah, sesuaikan proyek
   yang sudah ada — jangan migrasi engine proyek jalan tanpa perintah
   Zulfan (Hollow Crown tetap web/JS-nya, EMBERLINE tetap stack-nya).
3. **Ambil skill spesifik dari clone referensi** (baca SKILL.md-nya
   plain-read dari clone pin commit), terapkan tekniknya beneran
   sebagai engine/metode, bukan cuma dibaca. Laporkan skill/tool
   yang benar-benar kepakai.
4. **Tool sungguhan, bukan editan sendiri.** Visual/efek/animasi/
   ikon/background/figur wajib tool/engine/generate asli. Gerakan
   karakter wajib tool animasi skeletal/frame generate halus +
   bukti video, jangan cuma 1 tool, dilarang rig potongan/slice.
5. **Audit sebelum install apa pun:** LICENSE, SKILL.md/README,
   script install/package.json, maintainer + aktivitas terakhir.
   Pin versi/commit persis, install per proyek saja, bukan global,
   bukan `npx ...@latest`, bukan pipe curl ke shell.
6. **QC gerbang penuh sebelum preview:** screenshot asli dilihat
   sendiri berdampingan referensi, 0 console error, save lama
   terbaca, uji ringan di realme C53 (FPS/speaker bila relevan),
   full review 2–3+ sheet untuk Hollow Crown. Satu syarat gagal =
   GAGAL, perbaiki dan QC ulang, jangan preview/deploy.
   Hollow Crown wajib juga `hollow-crown-visual-qc`.
7. **Deploy hanya perintah eksplisit Zulfan per versi**, link biasa
   yang bisa dibuka HP, verifikasi link menyajikan versi baru.

## Router: kebutuhan → repo/skill

| Kebutuhan | Pakai | Catatan aman |
|---|---|---|
| Routing skill per engine/genre/disiplin | awesome-gamedev-agent-skills `router/` + 82 skill (Godot/Unity/Unreal/Bevy/Phaser/three.js/RPG/platformer/game-feel/UI/audio/save/shader/playtest) | Apache-2.0, clone pin `70affc7`. Baca 2–3 skill relevan saja. Script checker-nya audit dulu sebelum jalan. |
| Game 3D browser three.js | threejs-game-skills (director/gameplay/graphics/VFX/UI/QA) | MIT, clone pin `def2d5b`. URL thread typo `majidmanzarpou`, yang benar `majidmanzarpour`. Generator 3D/gambar/audio-nya bisa butuh API key berbayar (mis. Tripo) — DILARANG jalan/`probe_asset_credentials.sh` tanpa izin + kartu aman; pakai generate lokal/gratis yang sudah ada. |
| Aset 3D/rig/animasi Blender | blender-skills (28 skill: rigging, animation, retopo/UV, PBR, export, game-optimization) + skill lokal `blender-core` | MIT, clone pin `164b01d`. Script-nya jalan di dalam Python Blender — plain-read script persisnya dulu, jalankan hanya di file proyek sendiri, jangan install.sh/ps1. |
| Engine 2D/3D baru, export web/Android | Godot (MIT) + skill godot-* dari awesome-gamedev | Install per proyek versi pin dari rilis resmi, bukan clone engine. Cocok game baru/jam; jangan pindahkan Hollow Crown ke Godot tanpa perintah. |
| Game web 2D ringan | Phaser (MIT) + skill phaser-core/phaser-arcade-physics | Install npm per proyek versi pin. Pipeline efek Phaser postFX/shader untuk efek sungguhan. |
| Engine Rust ECS | Bevy (MIT/Apache-2.0) + skill bevy-ecs | Berat, pre-1.0 breaking; hanya bila proyek memang Rust/native. Bukan default HP-first Zulfan. |
| Level/tilemap 2D | LDtk (MIT, auto-tiling, loader engine) atau Tiled (editor GPL, format BSD; map buatan sendiri milik kita) | Pilih satu per proyek. Export JSON/TMX, validasi collision/entity di game, screenshot level di HP. |
| SFX retro/prosedural | jsfxr (Unlicense, v1.4.0, clone pin `b7b6aa2`) | Generate WAV lokal, dengarkan/verifikasi suara, jangan asal preset. Untuk SFX premium pakai tool audio lain yang sudah ada. |
| 3D generation dari gambar | TRELLIS.2 Microsoft (MIT) | Model GPU berat — JANGAN install lokal VM ini, jangan upload aset pribadi ke layanan pihak ketiga tanpa izin. Hanya kandidat bila ada GPU/layanan gratis resmi terverifikasi. |
| Kontrol editor Unity/Godot via MCP | unity-mcp CoplayDev (MIT) / godot-mcp Coding-Solo (MIT) | MCP = agen menjalankan aksi di editor. MATI default. Hanya bila proyek Unity/Godot nyata + Zulfan setuju sesi itu, pin versi, workspace proyek sendiri, tanpa kredensial/akun. |
| Cari tool/aset/resource baru | ai-game-devtools, magictools, 3d-resources, awesome-gamedev (katalog) | Katalog saja, bukan install. Tiap temuan: verifikasi lisensi aset per item (CC0/CC-BY/dll), harga, dan keaslian situs resmi sebelum dipakai; aset berlisensi tidak jelas = jangan masuk game komersial. |

## Larangan keras

- Jangan install 16 repo sekaligus, jangan `npx skills add` massal,
  jangan MCP server global, jangan script install dari thread.
- Jangan kirim API key/kredensial ke generator pihak ketiga;
  berbayar/kredit = izin Zulfan dulu, kunci lewat kartu aman.
- Jangan salin kode/aset GPL/AGPL ke game komersial Zulfan tanpa
  memahami kewajiban lisensinya; editor GPL (Tiled) dipakai sebagai
  tool terpisah, output map-nya yang dipakai.
- Jangan klaim tool/skill kepakai bila cuma dibaca; sebut yang
  benar-benar jalan + bukti screenshot/video/log QC.
- Jangan deploy/publish/submit jam dari skill ini; itu perintah
  terpisah Zulfan sesudah preview.

## Terpasang 17 Des 2026

- Skill lokal ini: `~/workspace/custom-skills/bikin-game-aman/`
- Clone referensi shallow sparse pin commit, script tidak dijalankan:
  awesome-gamedev-agent-skills `70affc740b0922045f13f673e582c9605b3e7069`
  (83 SKILL.md), threejs-game-skills
  `def2d5b2525bde4cfc1a4f4be33049f7a09c60c9` (10 SKILL.md),
  blender-skills `164b01d081a3a45920402b527c0dddb4b02a3b14`
  (28 SKILL.md), jsfxr `b7b6aa27d62f8f356db267276bf54b451555c49d`.
- Tidak diinstall: Unity/Godot MCP, Godot/Bevy engine, TRELLIS.2,
  Tiled/LDtk binary, katalog resource — masuk per proyek bila
  kebutuhan nyata + audit versi saat itu.
