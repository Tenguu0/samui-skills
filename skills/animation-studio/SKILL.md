# Animation Studio — Toolbox

## Kapan skill ini dipakai

- Gunakan skill ini saat the user meminta animasi, efek visual, suara, atau 3D untuk video — dan tidak ada skill agen khusus yang cocok (motion-design-skill, hyperframes, remotion-*, motion, hairline-*, anatomy, anatomy-reveal, scenario-blender).
- Gunakan skill ini sebagai peta jalan: kapan memakai Openverse API, WhisperX, librosa, GSAP, Lottie, Three.js, Tweakpane, atau Manim di pipeline klip GTA VI Zulfan (klip vertikal 1080x1920, ffmpeg + Hyperframes + gta-components, tayang di Instagram + Facebook Reels).
- Jangan gunakan skill ini untuk prinsip gerak dasar — itu tugas motion-design-skill (12 prinsip Disney, easing, durasi). Jangan gunakan skill ini untuk render — itu tugas hyperframes (HTML → MP4) atau remotion-* (React → MP4).

## Aturan umum

- Library di bawah ini TIDAK terpasang di VM (kecuali yang disebut). Jangan install package/library via npm atau pip tanpa perintah eksplisit Zulfan — dokumentasikan saja, lalu minta persetujuan bila sebuah tugas butuh install.
- Semua library JavaScript dipasang per proyek (`npm install <paket>` di folder proyek), bukan global.
- Semua library Python dipasang per kebutuhan (`pip install <paket>`), bukan di awal. Uji dulu dengan model kecil / file pendek sebelum dipakai rutin.
- Simpan lisensi dan atribusi tiap aset yang dipakai (audio, animasi, model) bersama file proyek.

## Openverse API — musik dan SFX gratis untuk klip

- Gunakan Openverse saat klip butuh musik latar atau efek suara dan tidak ada budget: 5,2 juta+ file audio gratis (Freesound, Wikimedia Commons, Jamendo), tanpa API key.
- Cari file dengan `curl "https://api.openverse.org/v1/audio/?q=whoosh&license=cc0&page_size=5"` — ganti `q` dengan kata kunci (mis. `engine rev`, `gunshot`, `epic orchestral`). Batas anonim: 20 request/menit, 200/jam.
- Jalankan `curl -o sfx.mp3 "<url unduhan dari field url>"` untuk mengunduh file yang dipilih. Campur ke klip dengan ffmpeg, mis. `ffmpeg -i klip.mp4 -i sfx.mp3 -filter_complex "[0:a][1:a]amix=inputs=2:duration=first[a]" -map 0:v -map "[a]" -c:v copy -c:a aac keluaran.mp4`.
- Utamakan `license=cc0` (tanpa atribusi, bebas dipakai). Bila memakai lisensi CC BY, simpan string atribusi dari field `attribution` bersama file proyek dan tampilkan di caption bila perlu.
- Jangan pakai file berlisensi ND (No Derivatives) untuk klip yang diedit/dipotong — ND melarang perubahan.
- Catat tiap file audio yang dipakai (judul, pembuat, lisensi, URL) di catatan klip supaya atribusi bisa dicek ulang.

## WhisperX — takarir per kata (caption karaoke)

- Gunakan WhisperX saat caption klip harus menyala per kata mengikuti ucapan (mis. ucapan Windah di klip GTA VI), bukan teks utuh per segmen.
- WhisperX BELUM terpasang: `pip install whisperx`. Butuh GPU untuk model besar (large-v2 <8 GB VRAM, 70x realtime); di VM ini uji dulu di CPU dengan model kecil (`tiny`/`base`) pada satu klip pendek sebelum dipakai rutin.
- Alurnya: transkripsi audio klip → timestamp per kata (VAD + forced alignment wav2vec2) → bangun caption kata-per-kata di komposisi Hyperframes (tiap kata muncul/menyala di waktunya) atau render subtitle dengan clip-subtitles.
- Diarization (pemisah pembicara) butuh token Hugging Face — jangan buat akun atau minta token tanpa perintah Zulfan.

## librosa — animasi sinkron ketukan musik

- Gunakan librosa saat klip sudah punya musik dan transisi/zoom/pop teks harus jatuh tepat di ketukan.
- librosa BELUM terpasang: `pip install librosa`. Ringan, jalan di CPU saja.
- Jalankan `python3 -c "import librosa; y, sr = librosa.load('musik.mp3'); tempo, beats = librosa.beat.beat_track(y=y, sr=sr); print(tempo, librosa.frames_to_time(beats, sr=sr))"` untuk mendapat BPM dan daftar waktu ketukan (detik).
- Umpankan daftar waktu ketukan itu ke komposisi Hyperframes sebagai pemicu: potong adegan, zoom, atau pop teks tepat di tiap beat — klip terasa dipotong mengikuti musik tanpa edit manual.

## GSAP — timeline animasi di komposisi

- Gunakan GSAP untuk menggerakkan overlay di komposisi Hyperframes/gta-components (timeline, tween, easing). GSAP kini 100% GRATIS termasuk semua plugin bonus (dulu Club GSAP).
- Pasang per proyek dengan `npm install gsap` atau CDN jsdelivr. Hyperframes sudah memakai GSAP sebagai adapter animasi default — ikuti pola timeline yang dipakai komponen gta-components.
- Untuk best practice dan easing (bukan implementasi GSAP mentah), baca dulu motion (ai-kit) dan motion-design-skill.

## Lottie — animasi vektor ringan

- Gunakan Lottie untuk animasi vektor ringan (JSON Bodymovin dari After Effects) yang diputar di atas klip: logo bergerak, ikon, stiker.
- Pasang dengan `npm install lottie-web`. Hyperframes mendukung Lottie sebagai adapter seekable — animasi bisa dicari ke frame tepat seperti animasi lain.
- Jangan pakai Lottie untuk animasi panjang/kompleks — itu tugas GSAP atau video biasa.

## Three.js dan kawan-kawan — adegan 3D di komposisi

- Gunakan Three.js (`npm install three`) untuk adegan 3D dan pergerakan kamera di dalam komposisi Hyperframes (ada adapter Three.js yang seekable).
- Tambahkan fisika nyata dengan react-three-rapier (`npm install @react-three/rapier`; v2 butuh React 19 + fiber v9, React 18 pakai v1).
- Tambahkan efek film dengan react-postprocessing (`npm install @react-three/postprocessing`): bloom, depth of field, noise, vignette.
- Tambahkan partikel dan VFX dengan three.quarks (`npm install three.quarks`; `quarks.r3f` untuk React): debu, api, asap, jejak. Ada visual editor + ekspor JSON.
- Jangan pasang ketiganya sekaligus tanpa alasan — mulai dari Three.js saja, tambah yang lain bila adegan membutuhkannya.

## Tweakpane — fine-tuning parameter adegan

- Gunakan Tweakpane (`npm install tweakpane`) saat parameter adegan (slider, warna, posisi) harus diubah langsung sambil melihat preview, tanpa edit kode berulang.
- Cocok untuk kalibrasi sekali (mis. posisi HUD, intensitas bloom), bukan untuk render akhir otomatis.

## Manim — video penjelasan animasi

- Gunakan Manim (`pip install manim`, Manim Community Edition) untuk video penjelasan dengan diagram, persamaan, dan transformasi geometri — gaya 3Blue1Brown.
- Bukan untuk klip gameplay GTA VI. Pakai Manim bila tugasnya video edukasi/penjelasan, bukan Reels.

## Skill terkait (baca dulu bila tugasnya cocok)

- gta6-clip-studio — payung pipeline klip GTA VI (pilih alat tiap tahap).
- hyperframes — render komposisi HTML → MP4 1080x1920.
- motion-design-skill — prinsip gerak, easing, durasi.
- motion (ai-kit) — best practice animasi Motion + CSS springs; audit MotionScore = Motion+ (berbayar).
- remotion-create / remotion-markup / remotion-render — pipeline Remotion resmi.
- ffmpeg-export — transcode, resize, potong, campur audio.
- clip-subtitles — render subtitle ke klip vertikal.
- clip-audio — bersihkan noise, pisah vokal/musik.
- anatomy / anatomy-reveal — gambar isometrik dan film reveal produk (anatomy-reveal butuh Node 20+, Chrome, ffmpeg, ImageMagick 7 — ImageMagick BELUM terpasang di VM ini).
- scenario-blender — 3D di Blender via MCP; butuh Blender 5.0+ + ekstensi Scenario + akun/API key Scenario (generasi berbayar; agen tidak pernah memegang API key).

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Openverse API](https://api.openverse.org/v1/) untuk pencarian dan unduhan audio gratis.
- [GSAP](https://gsap.com/) untuk dokumentasi timeline dan easing.
- [Three.js](https://threejs.org/) untuk dokumentasi adegan 3D.
- [Lottie](https://airbnb.io/lottie/) untuk pemutaran animasi vektor.
- [Manim Community](https://www.manim.community/) untuk video penjelasan animasi.
- [WhisperX](https://github.com/m-bain/whisperX) untuk transkripsi per kata.
- [librosa](https://librosa.org/) untuk analisis audio dan deteksi ketukan.
