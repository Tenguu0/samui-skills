---
name: video-ai-toolkit
description: Router tool video AI gratis dari postingan @AZ1Z1M (19 Des 2026, perintah Zulfan "Pakai aj jadiin skill video"). WAJIB dibaca+dipakai sebelum bikin/edit video apa pun (klip GTA, video cerita, promo, trailer): pilih tool per kebutuhan — sutradara/prompt, riset tren, render, audio, 3D/animasi — pakai engine sungguhan, laporkan tool yang benar-benar kepakai. Polymarket SKIP.
---

# Video AI Toolkit — Router

Prinsip Zulfan: tool dipakai beneran, jangan editan sendiri; riset dulu;
hasil bagus/perfect bukan lumayan; laporkan skill/tool yang benar-benar jalan.
Skill ini router — engine-nya skill/tool di bawah, bukan penggantinya.

## Router per kebutuhan

### 1. Berpikir seperti sutradara / prompt
| Tool | Repo | Status VM |
|---|---|---|
| Cinematic Video Master | github.com/ahmedhady007/Claude-Video-Prompts | ⚠️ 404 saat dicek 19 Des 2026 — jangan andalkan; pakai pengganti lokal |
| Motion Design Skill | github.com/lottiefiles/motion-design-skill | ✅ repo ada (MIT); prinsip timing/easing/koreografi — baca sebelum animasi teks/UI |
| Nuwa | github.com/alchaincyf/nuwa-skill | ✅ repo ada; belum dipasang — saring dulu sebelum install |

Pengganti lokal yang SUDAH ada (pakai ini dulu): `cinematic-shot-prompting`,
`muse-video-prompt-skill` (prompt video 6 bagian + extract_frames),
`video-director`, `video-beat-board`, `gsap-*` (timing/easing).
Aturan: storyboard/beat dulu sebelum render; tiap shot ada kamera, lensa,
cahaya, gerak, durasi, negative constraint.

### 2. Riset topik/tren
| Tool | Repo | Status |
|---|---|---|
| last30days | github.com/mvanhorn/last30days-skill | ✅ ada; belum dipasang |
| Social Media Research | github.com/nvndx/social-media-research-skill | ⚠️ 404 19 Des 2026 — skip |
| Scrapling | github.com/D4Vinci/Scrapling | ✅ ada; scraping publik saja, hormati ToS/robots, jangan bypass login/paywall |

Sudah ada: `agent-reach` (kanal publik saja), `muse-xkit` (X read-only),
`content-research-writer`, browser.search. Riset tren GTA/story pakai itu
dulu; Scrapling hanya bila perlu crawl publik terstruktur.

### 3. Render / merakit video (engine utama)
| Tool | Repo | Status VM |
|---|---|---|
| HyperFrames | github.com/heygen-com/hyperframes | ✅ skill `hyperframes` terpasang; HTML→MP4, Apache-2.0. Render lokal LAMBAT — overlay transparan + composite ffmpeg |
| Remotion + Skills | github.com/remotion-dev/remotion, /skills | ✅ skill remotion-* terpasang (best-practices, captions, create, render, dll). Lisensi: gratis individu/tim ≤3 |
| FFmpeg | github.com/FFmpeg/FFmpeg | ✅ ffmpeg 8.1.2 di VM; skill `ffmpeg-skill`, `ffmpeg-export`, `clip-edit-export` |

Pilih: teks/overlay animasi HTML → HyperFrames; komposisi React/caption
karaoke/data → Remotion; cut/zoom/subtitle/composite/export → FFmpeg.
Jangan render ulang full-frame bila overlay+ffmpeg cukup.

### 4. Suara, musik, beat
| Tool | Repo | Status |
|---|---|---|
| librosa | github.com/librosa/librosa | ❌ belum terpasang di python VM; install venv proyek bila perlu analisis beat/onset |
| AudioCraft | github.com/facebookresearch/audiocraft | ⚠️ berat (GPU) — VM 6GB, jangan install tanpa alasan kuat; musik pakai sumber bebas lisensi |
| Openverse | github.com/WordPress/openverse | ✅ API publik; cari audio/gambar CC — wajib cek lisensi+atribusi per item |

Sudah ada: `audio-mastering-nivela`, `clip-audio`, Piper/Chatterbox TTS
(`chatterbox-tts`; Piper pakai PYTHONPATH site-packages), voice Pondering
Canoe untuk cerita. SFX tidak boleh ngalahin backsound (aturan 19 Des).

### 5. Visual 3D & animasi
| Tool | Repo | Status |
|---|---|---|
| ComfyUI | github.com/comfyanonymous/ComfyUI | ⚠️ berat/GPU — tidak di VM ini; generate gambar lewat tool media/PixAI Zulfan |
| Babylon.js | github.com/BabylonJS/Babylon.js | npm per proyek; 3D web/game |
| react-three-fiber | github.com/pmndrs/react-three-fiber | npm per proyek; 3D React |
| lottie-web | github.com/airbnb/lottie-web | npm per proyek; animasi Lottie ringan di HyperFrames/Remotion |
| Blender MCP | github.com/ahujasid/blender-mcp | Blender 4.0.2 ✅ di VM + skill `blender-core`; MCP belum dipasang — pakai blender headless script dulu |

Sudah ada: `animation-studio`, `animation-repos-ethan`, `gsap-*`,
`bikin-game-aman` untuk game.

### SKIP
Polymarket Agent Skills / Polymarket Skills — SKIP uang asli (perintah
Zulfan). Jangan install, jangan paper-trading tanpa perintah baru.

## Aturan pakai — klip GTA (wajib)
Baca `gta6-clip-studio` + skill ini. Easter egg saja; to the point,
buang perjalanan/jeda mati, momen fokus utuh; cut+zoom punch+hook title
1–2 emoticon+label teks; narasi Inggris komen penting saja + subtitle
sinkron (jangan dobel bila in-game ada); full gambar blur atas-bawah
1080×1920, dilarang crop tengah; preview dulu sebelum upload; batch
12:00 & 20:00, Instagram hanya GTA. Engine: FFmpeg + HyperFrames overlay.

## Aturan pakai — video cerita (wajib)
Format Kelimutu persis (~/workspace/story-videos/FORMAT-VIDEO-CERITA-KELIMUTU.md):
frame krem, ilustrasi flat + foto asli berlabel kredit, angka kuning besar,
karaoke chips, voice Pondering Canoe, <3 menit target 2:50–2:58,
karakter flat hanya saat dibutuhkan. Engine: Remotion/HyperFrames +
FFmpeg; riset topik pakai last30days/agent-reach sebelum naskah.

## QC sebelum serah
Frame contact sheet dilihat mata; 0 frame hitam; loudness wajar, SFX di
bawah backsound; subtitle sinkron; teks tidak kepotong di HP; laporkan
tool yang benar-benar kepakai + yang gagal/404 apa adanya.
