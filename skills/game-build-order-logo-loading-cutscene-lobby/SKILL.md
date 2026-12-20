---
name: game-build-order-logo-loading-cutscene-lobby
description: "WAJIB dipakai tiap bikin/revisi/QC/audit/deploy game Zulfan (Hollow Crown, Rimba Strike, Last Lantern, EMBERLINE, game baru, make.fun game, jam/hackathon). Skill payung gabungan semua skill build game sebelumnya: urutan logo→loading→cutscene→lobby→gameplay, alur cerita, riset referensi + scan 24 jam, router engine/tool aman, manifest aset, figur/animasi tool sungguhan, UI, backsound+voice, balance, gerbang QC penuh, lisensi, deploy hanya gas Zulfan."
---

# Game Build Order — skill payung build game Zulfan

Perintah asal Zulfan 19 Des 2026 21:46–22:01 WIB: build game wajib
logo, loading screen, cutscene, lobby, baru gameplay + alur cerita;
pakai skill game + tool tambahan, tidak ada yang cocok cari GitHub/web;
search QC paling bagus; referensi game serupa diambil detailnya dan
diaplikasikan; backsound + voice karakter paling bagus menggambarkan
game; scan fitur game serupa 24 jam dikumpulkan baru lapor analisa;
skill ini diterapkan ke semua game dan digabung dengan skill build
game sebelumnya.

## 0. Sumber gabungan + resolusi konflik

Skill ini menggabungkan aturan dari skill lama berikut. Skill lama
tetap ada sebagai referensi detail; bila bertabrakan, urutan menang:
**perintah Zulfan terbaru > skill ini > skill lama > referensi luar.**

| Skill lama | Yang diambil ke sini |
|---|---|
| `bikin-game-aman` | Router engine/repo AKhomssi, audit lisensi sebelum install, pin versi, larangan MCP/npx latest/API berbayar |
| `reference_first_game_rebuild` | Riset+ukur referensi dulu, matriks audit, QC checker terpisah, deploy ditahan |
| `game-universe-studio` | Manifest aset JSON + validator sebelum generate art/kode |
| `hollow-crown-visual-qc` | Gerbang QC Hollow Crown (379 gerbang per 19 Des 21:51) — untuk Hollow Crown file itu tetap WAJIB dibaca penuh, ringkasan di sini tidak menggantikannya |
| `epic-seven-reference` | Angka terukur lobby/battle/summon/journal/shop/stage Hollow Crown |
| `animation-studio` + `animation-repos-ethan` + `claude-animation-base` + `motion-design-skill` + `gsap-*` | Toolbox animasi UI/overlay/efek, prinsip gerak, repo animasi aman |
| `blender-core` (+ blender-skills clone) | Aset/rig/animasi 3D, export game, QA aset |
| `audio-mastering-nivela` + `chatterbox-tts` + `tts-voiceover` | Loudness terukur, voice karakter, QC audio |
| `frontend-design` + `design-system` + `ui-ux-pro-max` + `canvas-design` | Identitas visual khas, token desain, aturan UI/aksesibilitas |
| `webapp-testing` + `verification-before-completion` | Playwright screenshot/console, bukti sebelum klaim selesai |
| `makefun_bounty_submission` (bagian game) | Kriteria juri game, simulasi/practice-grade, window submit |

Konflik yang sudah diselesaikan (jangan hidupkan aturan lama):
- **Lobby Hollow Crown = 1 hero utama saja**, tanpa bartender/NPC,
  tanpa 4 hero formasi duduk (perintah 19 Des 16:10 menggantikan pola
  Epic Seven 4 hero di skill lama). Angka grounding/skala Epic Seven
  tetap dipakai, jumlah figur mengikuti perintah terbaru.
- **Landscape saja** untuk game Zulfan; screenshot portrait hanya untuk
  membuktikan overlay PUTAR HP, bukan layout portrait kedua.
- **Scroll, bukan slide/swipe/pagination** kanan-kiri, semua daftar.
- **Potret kotak berbackground hanya di kartu hero + kartu summon**;
  entrance figur+nama, layar lain figur blend tanpa kotak.
- **Tanpa bulet kuning/kotak dekoratif**, tanpa panel biru/ungu polos,
  tanpa emoji sebagai ikon final, tanpa teks "ULTIMATE".
- Kritik Zulfan berlaku ke **semua elemen sejenis**, bukan hanya yang
  disebut; tiap kritik jadi gerbang QC permanen hari yang sama.

## 1. Urutan wajib + alur cerita

Tiap game, tanpa kecuali, urutan tampil pemain:

1. **Logo** — splash logo sendiri pertama (bukan nempel loading),
   aset tool/generate sungguhan bukan vektor datar manual, fade/sting
   suara, tap untuk lewati, utuh tidak terpotong di semua rasio HP.
2. **Loading screen** — poster/art full-screen premium (hanya aset
   yang lolos gerbang blend), progres nyata (bar + %, bukan animasi
   palsu), tips lore/gameplay, tanpa panel kotak, logo tidak tertutup
   teks/figur.
3. **Cutscene** — cerita pembuka sebelum lobby/gameplay: konflik,
   tujuan, tokoh dikenalkan dengan nama/motif. Panel/animasi + voice
   bila ada, tap/SKIP jelas, bisa di-replay dari lobby/galeri cerita.
   Pemain baru: hook cerita (+ battle/tutorial pertama bila genre-nya)
   DULU, form nama/akun sesudah hook, tidak pernah form dulu.
4. **Lobby** — pusat game: figur utama blend penuh, menu tepi, pusat
   bersih, akses semua mode/sistem yang sudah unlock (dan menu event
   terlihat sebelum unlock bila referensi genre begitu), backsound
   jalan, tombol fullscreen terlihat.
5. **Gameplay** — baru masuk permainan.

**Alur cerita wajib tertulis sebelum build**: pembuka → konflik →
tujuan → progres level/bab (tiap bab menaikkan taruhan) → klimaks →
ending/epilog + arsip cerita. Janji cerita di cutscene wajib terjadi
di gameplay (mis. "Guardian wakes" harus benar-benar bangun). Ending
tidak boleh 2 baris dialog bila prolog panjang. Nama/motif hero dan
villain jelas; boss antar-level beda pola/gimmick, bukan reskin.

**Full screen landscape HP**: canvas = viewport persis, tanpa bar
hitam/pillarbox (fill tema menyamarkan bukan full screen sejati),
tombol fullscreen persisten safe-area + kunci landscape + overlay
PUTAR HP di portrait, handler resize/orientasi/`visualViewport`/
fullscreenchange, layout relatif tinggi layar (tablet tidak melayang/
terpotong), fallback jujur bila fullscreen API tidak ada (iPhone
Safari). QC membuktikan `fullscreenElement` + screenshot beberapa
viewport HP, dan tetap belum terbukti sampai tes HP asli realme C53.

## 2. Riset dulu: referensi, scan 24 jam, QC terbaik

- **Riset sebelum kode/aset**: referensi game sekelas + tiap layar/
  elemen yang mau dibuat. Kumpulkan screenshot referensi semua layar
  utama (title/loading, lobby, battle/gameplay, formasi, kartu,
  summon, shop, bag, stage, profil, setting), **ukur** (tinggi figur
  % layar, horizon, lebar menu/panel, ukuran ikon, pusat bersih),
  tulis checklist per layar termasuk yang referensi tidak pernah
  tampilkan. Referensi = pola, jangan salin aset/nama/ikonnya.
- **Scan fitur game serupa 24 jam**: tiap jam kumpulkan diam-diam
  (fitur, detail referensi, QC terbaik, backsound/voice, tool/skill
  GitHub/web) per genre game kita, baru lapor analisa urut dampak
  sesudah 24 jam / besok pagi sesuai perintah. Usulan besar baru:
  tanya Zulfan dulu sebelum menerapkan; yang sudah disetujui atau
  jelas dibutuhkan game langsung masuk lokal.
- **Search QC paling bagus** sebagai riset tersendiri: gerbang visual,
  interaksi, performa, aksesibilitas, kelengkapan elemen diturunkan
  sendiri dari referensi + aset internal terbaik sebelum preview.
  Zulfan bukan QA; jangan tunggu dia menemukan kelas cacat yang sama
  dua kali.
- Referensi meleset 2x: berhenti cari buta, tanya model pendamping/
  Zulfan contohnya. Gambar referensi dilampirkan langsung di chat.

## 3. Router engine/tool (aman)

Pilih 2–3 skill/tool relevan saja, jangan install semua. Jangan
migrasi engine proyek jalan tanpa perintah Zulfan (Hollow Crown tetap
web/JS, EMBERLINE tetap stack-nya).

| Kebutuhan | Pakai |
|---|---|
| Routing skill per engine/genre/disiplin | awesome-gamedev-agent-skills clone pin `70affc7` (Godot/Unity/Unreal/Bevy/Phaser/three.js/RPG/platformer/game-feel/UI/audio/save/shader/playtest), baca 2–3 SKILL.md relevan dari clone |
| Game web 2D ringan | Phaser (MIT), npm per proyek versi pin, postFX/shader untuk efek sungguhan |
| Game 3D browser | three.js + threejs-game-skills clone pin `def2d5b`; generator API berbayar (Tripo dll) dilarang tanpa izin + kartu aman |
| Engine 2D/3D baru export web/Android | Godot (MIT) rilis resmi versi pin per proyek; game baru/jam, bukan pindahan Hollow Crown |
| Aset/rig/animasi 3D | Blender + `blender-core` + blender-skills clone pin `164b01d`; script plain-read dulu, jalan hanya di file proyek sendiri |
| Level/tilemap 2D | LDtk (MIT) atau Tiled (editor GPL, output map milik kita), satu per proyek, validasi collision/entity + screenshot HP |
| SFX retro/prosedural | jsfxr clone pin `b7b6aa2`, generate WAV lokal, dengarkan hasilnya |
| Animasi UI/overlay | GSAP (gratis), anime.js, Motion/affectui, Lottie (vektor ringan), Konva (canvas 2D) — pin versi, per proyek |
| Prinsip gerak | `motion-design-skill` (12 prinsip, easing, durasi, emosi gerak) sebelum implementasi |
| Katalog tool/aset baru | ai-game-devtools/magictools/3d-resources/awesome-gamedev = katalog saja; verifikasi lisensi per item, harga, situs resmi |
| MCP editor Unity/Godot, TRELLIS.2, Bevy | MATI/bukan default: hanya proyek nyata + persetujuan Zulfan sesi itu, pin versi, tanpa kredensial; TRELLIS jangan install lokal VM ini |

Clone referensi: `~/workspace/research_notes/akhomssi-game-repos/` dan
`~/workspace/research_notes/ethan-animation-repos/KATALOG.md` (baca
saja, script tidak dijalankan).

**Audit sebelum install apa pun**: LICENSE, SKILL.md/README, script
install/package.json, maintainer + aktivitas terakhir. Pin versi/
commit persis, install per proyek bukan global, bukan `npx ...@latest`,
bukan pipe curl ke shell, bukan MCP global. API key/kredit/berbayar =
izin Zulfan dulu lewat kartu aman, jangan kirim kredensial ke
generator pihak ketiga. Kode/aset GPL/AGPL jangan masuk game komersial
tanpa paham kewajibannya; aset lisensi tidak jelas = jangan dipakai.
Simpan lisensi/atribusi tiap aset bersama proyek.

## 4. Manifest aset sebelum generate

Game browser baru/prototipe: tulis manifest JSON dulu (viewport,
turnaround karakter 4 view + palet 3–6 warna HEX + fitur invarian,
sprite animasi frames/fps/tile, audio cues, showcase card kontras
≥4.5), validasi dengan
`~/workspace/custom-skills/game-universe-studio/scripts/game_manifest_validator.py`
(BLOCKER diperbaiki, WARN diperbaiki atau disengaja), baru generate:
turnaround dulu, sprite dari turnaround supaya palet/proporsi terkunci.
Aturan field: `game-universe-studio/references/`.

## 5. Visual, figur, animasi — tool sungguhan

- **Dilarang sebagai hasil akhir**: rig potongan/slice gambar geser,
  vektor datar, overlay warna polos, medali prosedural, emoji/default
  framework, editan manual Muse. Visual/efek/cahaya/partikel/ikon/
  background/figur wajib tool/engine/generate sungguhan yang diriset
  sebelum build, tanpa menunggu disuruh. Lebih dari satu tool bila
  satu tidak cukup; bila hasil belum setara referensi, ganti/tambah
  tool, jangan serahkan "lumayan" — standar bagus/perfect.
- **Gerakan karakter** = rigged/puppet sungguhan (jalan, lompat,
  bicara, ekspresi, idle bernapas, attack pose) via tool animasi
  skeletal (mis. Rigby2D) atau frame generate halus, dibuktikan
  **video** gerakan, bukan screenshot diam. Animasi kelas sesuai peran
  (mage cast di tempat, bukan lunge seperti warrior).
- **Satu figur konsisten** semua layar: lobby/kartu/poster tampak
  depan, battle tampak samping hadap-hadapan (Hollow). Grounding:
  kaki/kursi/meja kontak lantai + bayangan kontak lunak di titik
  sentuh, skala perspektif jauh kecil dekat besar, pose rileks
  sendiri-sendiri, brightness/cahaya blend background, tepi figur
  tidak terlihat, wajah bebas UI, figur fokus utuh termasuk
  sayap/senjata/rambut.
- **Efek**: shader WebGL/Phaser postFX (bloom/glow/god rays), partikel
  engine, sprite efek asli; skill = efek gambar asli + nama skill,
  ikon skill beda tiap jurus beda (sama hanya bila jurus sama, normal
  attack sama dalam class), ultimate megah berlapis tanpa bulet
  kuning/kotak dan tanpa teks ULTIMATE, splash potret + nama ultimate
  font khas hero di perut potret (Hollow).
- **Provenance**: catatan per kelas aset tool apa yang benar-benar
  menghasilkan; laporan menyebut tool yang benar-benar jalan + bukti,
  bukan yang dibaca/diniatkan. Aset yang sudah ada di folder proyek
  wajib dipakai dulu sebelum generate baru (jangan fallback emoji
  karena aset tidak disalin ke folder game).

### Angka Hollow Crown (dari epic-seven-reference, pola bukan salinan)

Horizon lobby 40–45% H, lantai ±55% bawah; hero duduk depan
0,28–0,32H landscape lebar ≤15% W, belakang 0,72×; meja 0,24–0,30W;
kaki depan 0,84–0,88H; kursi ≤55% tinggi hero, tanpa takhta/sofa,
tanpa disc/karpet/rune kontras di lantai, bayangan cokelat-hitam
alpha ≤0,26; menu kiri ≤9% W kanan ≤16% W, pusat 55%×60% bebas panel;
tanpa nama/list hero/senjata di lobby. Battle unit 12–20% H (jangan
kegedean/dekat musuh), lantai arena 50–60% bawah, skill kanan bawah,
turn order tepi, HP label kecil tidak bertumpuk, bar HP/MP lembut
tidak neon. Summon art 75–95% H, rail banner 18–22% W, pity/odds/
saldo selalu tampil. Journal grid 52–58% W sel 6–8% W. Shop NPC kiri
20–24% daftar kanan 62–68%. Stage daftar kiri 20–24%. Formasi hero
32–45% H roster kanan 16–20% W, tanpa panel enemy/cadangan bawah,
klik hero = daftar pengganti scroll kanan. Loading/title logo
42–52% W, progres kecil 92% H. Warna cokelat-hitam hangat + navy
panel + emas frame; hijau hanya aksi positif; ungu hanya rarity/
banner. Pity SSR 50/UR 150, summon 6 bar, energy 150, English default.
Detail + 379 gerbang: `hollow-crown-visual-qc` wajib dibaca penuh.

## 6. UI/UX

- Identitas visual khas dunia game (bukan template/default AI):
  token warna 4–6 hex bernama, tipografi display+UI disengaja
  (judul serif fantasy letterspaced foil emas untuk Hollow, UI sans
  bersih kecil, angka tabular), layout dari subject matter game.
  Satu elemen memorable, sisanya disiplin. Semua default framework
  diganti tema game di semua bar.
- UI tepi, pusat bersih; profil kiri atas, currency/setting kanan
  atas; ikon satu bahasa token (ukuran tampil + ketebalan stroke
  sama semua layar), terbaca di HP, bukan emoji/anak-anak.
- Teks utuh tidak terpotong, kontras terbaca (odds ≥7:1), tes
  brightness rendah + silau, teks 200% grid reflow tanpa potong,
  kata kunci instruksi disorot + ikon pendamping.
- State pressed/selected/disabled tidak menggeser layout; animasi
  menu tetap jalan saat pause; densitas HUD bisa diatur; layout
  cermin tangan kiri utuh; prompt mengikuti binding aktif; tutorial
  bisa diulang + pause menampilkan tujuan/kontrol; state partial
  jujur (bagian gagal retry sendiri, bukan error total); slot save
  thumbnail + chapter + tujuan terakhir; flash ≤3/detik termasuk
  reveal serentak (stagger ±90ms/kartu); hormati reduced-motion.
- Pengaturan full layar kategori kiri, isi list baris rapi bukan
  balon/kartu; balon dialog tidak menutupi muka/bar penting; tiap
  bar/panel/label wajib fungsi nyata — sistem mati, item teks saja,
  bar duplikat, label tanpa guna dihapus/dibangun ulang.

## 7. Backsound + voice karakter

- **Backsound paling gede, menggambarkan game**: musik tema sesuai
  genre/dunia/faksi, loop panjang (≥90 detik, bukan 16–33 detik
  diulang), track beda per area/bab/boss secukupnya, jalan dari
  lobby/cutscene sesudah gesture pertama, tidak bisu di logo–lobby.
  Urutan loudness **terukur** (bukan angka volume nominal): backsound
  > voice > SFX; voice ducking musik turun lalu balik. Ukur dengan
  ffmpeg/ffprobe + loudnorm (`audio-mastering-nivela`): inventaris
  stream, ukur file utuh dan hasil akhir codec, pisahkan pengukuran
  dari klaim dengar, jangan klaim intelligibility dari RMS saja.
  QC dengar di speaker HP asli bila bisa; headless hanya membuktikan
  angka, laporkan jujur.
- **Voice karakter** sesuai kepribadian/faksi/peran, beda tiap tokoh
  kunci: Kokoro-82M (Hollow hero), Piper (Last Lantern/Rimba),
  Chatterbox (clone hanya dengan hak atas suara referensi, watermark
  Perth, MIT), TTS lain yang terverifikasi. Voice lobby/dialog kunci
  semua hero/tokoh, bukan 8/201; ultimate voice + duck. speechSynthesis
  perangkat = cadangan rapuh (bisa senyap antarperangkat), bukan voice
  final. Minta Zulfan dengar take sebelum dipakai bila ragu.
- **SFX** di bawah musik: jsfxr prosedural, Openverse CC0 (simpan
  atribusi CC BY, jangan ND untuk yang diedit), tool audio lain;
  pitch variation, sinkron impact/damage, UI/coin/heal/skill/summon
  tidak dimatikan total. AudioContext resume di gesture pertama,
  peak gain manifest ≤0.4 untuk cue prosedural.

## 8. Gameplay, obstacle, balance, genre

- Sistem lengkap sejak awal: goal, rules, win/lose/score, start+
  restart, pause/mute, save/continue/checkpoint, high-score, setting
  yang benar-benar mengubah yang dijanjikan. Tiap sistem terjangkau,
  terisi item/data, dan benar-benar dipakai di permainan.
- **Obstacle/stage bagus**: variasi nyata antar-level (tema, mekanik,
  obstacle, boss gimmick), bukan 2 level mirip; ambil 1–2 detail
  terbesar per usaha dari referensi genre (mis. run-and-gun: grenade/
  POW rescue/cover; TD: targeting First/Strong/Close, stage select,
  flag meter; horror: Continue/night select, voice per malam,
  counterplay unik tiap hantu, codex lore).
- **Game-feel** dari referensi: coyote time, jump buffer, variable
  jump, hitstop, camera lookahead, fall gravity, score popup, vibrate
  secukupnya — diukur/diuji, bukan diklaim.
- **Balance dibuktikan simulasi/playtest** di progresi rendah/
  tengah/maks: rate+pity vs tulisan, damage vs HP (durasi battle
  masuk akal), turn order, gating kesulitan, daily limit, mode tahan
  lebih dari beberapa menit, bot menang/kalah wajar + rasa susah
  manusia. Angka target dari riset referensi, hasil ukur dicatat.
- **Annex genre kita**:
  - Hollow Crown: anime dark-fantasy RPG medium, scroll, lobby 1
    hero, guild/arena/pity/banner/Spirit (tanpa beast/bestiary),
    hero-less start + tutorial + diamond awal, cutscene awal/story +
    galeri, reset hanya dev mode Zulfan, mode ringan HP lemah +
    transisi bersih tanpa seam/scan, APK auto-update memuat web.
  - Rimba Strike: run-and-gun landscape, obstacle/jurang/jembatan/
    moving platform/cover/barrel/spike, save + level terkunci
    progresif, boss beda tiap level.
  - Last Lantern: horror landscape desktop+HP, desa Jawa kuno, 6
    ublik, hantu Indonesia random adil, warga lari masuk rumah, Pak
    Kyai kadang + malam 7 vs Buto Ijo, comic cutscene Slamet+Karto,
    DAY card, ngantuk tap 15x tombol lain mati, Continue malam.
  - EMBERLINE: tower defense draft roguelite+relic+rute berganti;
    build live masa penjurian dibekukan, perbaikan lokal deploy
    sesudah pengumuman.
  - make.fun/jam game: baca brief + kriteria juri dulu, bangun
    sesudah window buka di sesi baru, practice-grade/simulasi 2–3
    varian pilih terbaik, genre checklist terlihat di screenshot +
    source outline menamai sistem, badge/About/LICENSE/kit check
    sebelum submit, entry fee terverifikasi nol untuk bounty gratis.

## 9. Gerbang QC — satu gagal = GAGAL

QC bukan cek fungsi jalan. Standar setara referensi, bagus/perfect.

1. **Matriks audit** sebelum cek: tiap layar/elemen/sistem/figur/
   kontrol/mode/stage = baris, gerbang = kolom, sel = LOLOS/GAGAL/
   BELUM-TEST + bukti (screenshot/video/ukuran/simulasi). Belum-test
   = gagal. Audit semua dalam satu sweep, bukan satu-satu/sampel.
2. **Screenshot asli semua layar** ukuran HP landscape (+ portrait
   overlay), termasuk panel dalam/modal/detail, crop kontak kaki/
   kursi; dilihat sendiri (`muse.read`) berdampingan referensi dan
   versi terbaik sebelumnya; skor grounding/proporsi/pose/ikon/pusat
   bersih/blend terpisah dari console error. Regresi layar mana pun
   dari versi terbaik = kembalikan.
3. **Video interaksi nyata**: gerakan figur, efek, tap memicu reaksi,
   idle bergerak, ultimate/summon, fullscreen. Screenshot diam tidak
   membuktikan rig kaku/overlay polos.
4. **Klik semua kontrol** di ukuran HP: merespons, membuka yang
   dijanjikan ikon/label, tidak mati/macet/salah rute; scroll tidak
   memicu kontrol di bawah jari, panel buka lagi sesudah tutup,
   scroll region sampai ujung + posisi bertahan, back path benar.
5. **Sweep sisa/default**: teks/panel versi lama, label campur bahasa,
   potret kotak di luar kartu/summon, bulet kuning/kotak dekoratif,
   figur kepotong tangan/kaki/slice, arah hadap campur, skala kepala
   tidak konsisten, blur di ukuran tampil/zoom, elemen menutupi wajah/
   bar penting, tombol melayang dari objeknya, warna makna tidak
   konsisten per varian. Aturan sekali = semua layar selamanya.
6. **Fungsi + data**: 0 console error, 0 request gagal, save lama
   terbaca, CP/angka masuk akal, aset tidak download ulang kunjungan
   berikutnya, state partial/retry, aset 404 fallback ketahuan.
7. **Balance + performa terukur**: simulasi §8; load time, FPS layar
   terberat, bobot aset; virtualisasi/lazy-load grid panjang, kompres
   aset tool sungguhan, ukur lagi. Mode ringan HP lemah. Bukti HP
   asli realme C53 (fullscreen/FPS/speaker/save) adalah blocker
   bersama — headless tidak menggantikannya, laporkan jujur.
8. **Checker terpisah dari builder** (agen lain atau pass segar):
   screenshot+main ulang dari matriks, tidak percaya laporan builder.
   Skill/tool QC benar-benar dijalankan sebagai engine cek
   (`webapp-testing` Playwright, bot gameplay terport ke alur versi
   ini + log PASS tersimpan), dicatat tool mana menghasilkan bukti
   mana. Membaca skill ≠ memakai skill.
9. **Perbaiki semua kegagalan yang terlihat sendiri, screenshot
   ulang, ulangi sampai 0 kekurangan diketahui.** Jangan preview/
   lapor progres selagi kekurangan yang bisa diperbaiki masih ada;
   lapor awal hanya blocker butuh Zulfan atau status jujur bila
   ditanya. Preview = 2–3+ contact sheet berlabel semua layar +
   titik referensi yang kini setara + matriks audit; partial hanya
   bila Zulfan minta layar itu. Satu sel gagal/belum-test menahan
   seluruh preview/deploy.
10. **Verifikasi sebelum klaim** (`verification-before-completion`):
    klaim lolos/selesai/deploy hanya dengan bukti segar perintah/cek
    yang baru dijalankan; "seharusnya/probably" = belum terbukti.

## 10. Deploy, submit, laporan

- **Deploy hanya gas eksplisit Zulfan per versi**, link web biasa
  bisa dibuka HP (bukan zip), file orisinal lengkap. Persetujuan
  preview ≠ persetujuan deploy. Sesudah deploy buka link persis yang
  dipakai Zulfan, verifikasi menyajikan versi baru di ukuran HP
  (cache/hosting limit bisa diam-diam menyajikan lama). Jangan klaim
  deploy dari build lokal/tanda terima upload saja.
- Submit jam/bounty: baca rules resmi penuh dulu, preview sebelum
  submit, deadline/judging dicatat, jangan submit karya lama ke jam
  yang melarangnya.
- Update Room Kerjaan Tsunade kategori Game tiap status berubah,
  tanpa rahasia. File besar lokal dihapus hanya sesudah upload/deploy
  terverifikasi; preview/model patokan belum deploy jangan dihapus.
- **Laporan wajib**: apa berubah di layar vs referensi (bukan nomor
  versi saja), skill/tool yang benar-benar kepakai + bukti
  screenshot/video/log, matriks QC per item LOLOS/GAGAL + alasan,
  kekurangan jujur (HP asli, voice, loudness, sistem simulasi),
  link live terverifikasi, keputusan yang menunggu Zulfan.

## Checklist ringkas sebelum preview/deploy

- [ ] Logo → loading → cutscene → lobby → gameplay, alur cerita utuh
- [ ] Full screen landscape tanpa bar hitam + tombol fullscreen
- [ ] Referensi diukur, detail genre diaplikasikan, berdampingan lolos
- [ ] Tool/skill sungguhan jalan + provenance + lisensi aman/pin versi
- [ ] Figur blend, grounding, gerakan video, ikon asli, tanpa default/
      emoji/bulet kuning/kotak/potret kotak di luar kartu
- [ ] Backsound terukur paling gede > voice > SFX, voice khas tokoh
- [ ] Obstacle/stage/boss variasi, balance simulasi, save/continue
- [ ] Matriks audit semua sel LOLOS + bukti, checker terpisah, 0 error
- [ ] HP asli realme C53 atau kekurangan itu dinyatakan jujur
- [ ] Deploy hanya gas Zulfan + link terverifikasi versi baru
Selalu masukkan kritik/perbaikan Zulfan ke skill hari sama. Double touch/layer scroll: satu bar satu layer, scroll tidak menggerakkan layer lain, touch tidak dobel, QC semua bar.
Close/back layer balik layer sebelumnya, bukan lobby, kecuali memang dari lobby. QC semua bar.
Icon tidak boleh kotak hitam/background tempelan, blend transparan penuh, audit menyeluruh semua icon/layar.
Bar posisi beraturan rapi sejajar, ukuran konsisten, tidak tumpang tindih, audit semua bar/layar.
Kebanyakan bar generalisasi kategori umum, pemain tidak pusing, bar utama sedikit jelas.
Figur/kartu hero formasi wajib icon class di samping, audit roster/formasi/kartu.
Formasi tiap mode sendiri-sendiri, tidak sinkron formasi awal, hero diatur per mode.
Render hero tidak boleh lemot HP, performa lancar prioritas, mode ringan otomatis, QC FPS HP lemah.
Bar download resource atas sebelah profil lobby persen 1-100 nyata, aset hero hilang audit.
Tombol Save formation bawah Spirit dekat kotak kanan/bar bawah.
Arah badan figur hero benar tidak terbalik, audit semua figur/layar.
Figur hero bar hero + preview kanan menghadap depan semua.
Arena formasi Attack/Defense saja, edit tetap Arena, back Arena, hapus tap change random, formasi per mode.
Formasi tiap mode di mode itu + Save, Arena Attack/Defense, mode lain biasa, tidak ke bar lobby.
Formasi pusat lobby semua mode + formasi tiap mode sendiri, back mode bukan lobby.
Bar HP battle posisi benar audit semua mode. Render figur hero lengkap dulu baru deploy.
Figur full tidak kepotong kotak, gerakan battle tool sungguhan bukan wayang gambar.
Cutscene hero ilustrasi ekspresi sesuai cerita dari awal, audit semua cutscene, tanpa kotak/kosong tulisan.
Audit coba semua mode elemen kurang tambah preview semua sebelum deploy.

## Annex perbaikan 19 Des 2026 malam + kritik Zulfan (wajib)
### Umum semua game
- Performa paling penting (22:16): render hero/figur tidak boleh lemot HP. Mode ringan otomatis tier FPS, cap resolusi internal, cache sprite ukuran tampil, jangan repaint board/layar tertutup overlay, throttle HUD DOM, batasi partikel/glow/shadow/backdrop-filter, aset downscale ukuran tampil, ukur baseline kosong + FPS headless, label HP asli belum terbukti. QC PASS palsu dilarang: handler error/404 sebelum navigate, 404/overflow=FAIL, fullscreenElement dibuktikan, klik nyata, screenshot semua layar/mode, contact sheet 2-3+, coba semua mode sendiri, elemen kurang tambahkan.
- Backsound loop >=90dtk loudnorm terukur musik paling gede > voice > SFX, ducking voice, sting logo, musik lobby/cutscene sesudah tap. Voice file TTS khas tokoh, bukan speechSynthesis final.
- Logo aset tool, loading poster/progress nyata, cutscene figur full blend ekspresi+dialog sesuai cerita, lobby pusat kategori umum ringkas, gameplay. Fullscreen edge-to-edge landscape tanpa bar hitam/blur, portrait overlay pause, varian portal tanpa tombol fullscreen sendiri bila portal melarang.
- Kritik berlaku semua elemen sejenis hari sama, jadi gerbang QC.

### Hollow Crown
- Scroll/touch: satu layer scroll aktif, scrollbar tidak dobel 2 layer, scroll tidak tembus layer belakang, drag tidak klik, double-touch/debounce. Close/back stack: Pass layer1 close balik layer2/LiveOps bukan lobby; semua bar balik layer sebelumnya.
- Lobby bar beraturan grid/spacing, kategori umum Play/Heroes/Summon/Guild/Events/Shop, kebanyakan bar dilarang. Icon semua layar transparan blend, kotak hitam dilarang, audit icon close-up.
- Formasi: pusat lobby hub semua mode boleh; tiap mode formasi+hero sendiri di mode itu tanpa masuk pusat, back tidak lobby, Save tiap mode posisi tidak nempel Spirit/kotak kanan/bar bawah. Arena saja Attack/Defense, edit tetap Arena, hapus tap-to-change random. Mode lain formasi biasa. Icon class asli samping figur/kartu/formasi/kotak kanan ganti hero/roster/summon/battle.
- Download resource bar atas sebelah profil lobby persen 1-100 nyata loader, audit aset hero hilang, placeholder rapi, 100% hilang. Render semua figur hero lengkap dulu baru kabari deploy; belum lengkap jangan suruh deploy.
- Figur full tidak kepotong kotak, arah badan tidak terbalik, bar hero+preview kanan menghadap depan semua. Battle gerak tool skeletal/frame halus sungguhan bukan wayang/rig slice/GSAP squash saja, bukti video.
- Bar HP battle posisi benar di atas figur semua mode, boss bar atas, SPIRIT kosong bukan 0/0. Labyrinth roguelike tiap node 3 pilihan buff/hero/heal diterapkan nyata + progres run.
- Cutscene hero ilustrasi ekspresi+dialog, kosong/kotak dilarang. Pemain baru cutscene hook dulu form nama sesudah.
- Hasil scan896 lokal: kategori lobby, scroll 1 layer, Pass back LiveOps, formasi per mode Arena Attack/Defense, icon transparan+class, download bar nyata, HP bar, Labyrinth 3 pilihan, voice lobby 201/201, musik 15x98dtk. BELUM deploy: animasi skeletal, realme, download 100%, save lama/epilog/claim QC, bobot deploy.

### Rimba Strike v5 live
- Layout relatif H, save/checkpoint/high-score, L2 terkunci, level/boss beda, Guardian bangun, Arka vs Kala, grenade+POW, touch tidak terbalik+cermin kiri, logo/poster tool, musik 96dtk voice 16, perf cap 990x460 atlas light mode. QC 52/52 deploy terverifikasi, realme belum.

### Last Lantern v18 lokal
- EXPAND edge-to-edge, portrait pause, lobby Continue/night select/codex/settings/replay, kalah retry malam sama, cover+zip siap, gamelan 96dtk voice kunci ducking, walk sheet tool counterplay beda, perf light otomatis aset 4,6MB. QC 34/34 bot+simulasi menang, belum submit, realme belum. Deadline ingatkan 1 hari+1 jam sebelum.

### EMBERLINE v32 lokal
- Base v30+v31.1 MAX_TIER4, aset asli 40, HUD 844x390 tidak kepotong, portal CrazyGames tanpa fullscreen sendiri, cutscene cocok pembicara+epilog, voice Piper musik 95,5dtk, targeting/save/obstacle/reduced-motion, perf auto-tier aset 994KB. QC 38 PASS 1 FAIL realme, jangan deploy sebelum 30 Des + keputusan Berkah Fajar/Malam Harian.

### Kritik lama annex
- Hollow 379 gerbang file QC tetap wajib baca penuh; pity/odds, nama ultimate perut, entrance tanya model lain, gambar lampir chat, 201 hero.
- Rimba full edit skill+tool, English default, kredit Zulfan Amin Taufiq (Tenguu_0)+muse.ai.
- Last Lantern folklore label legenda, 6 ublik, hantu blur menutupi Slamet, blangkon, spawn adil, Pak Kyai, DAY card, sleep tap15, cover jam terverifikasi.
- EMBERLINE balance Tier4 Brutal jangan rebalance, anti-scroll footer, sprite lukisan, CrazyGames P0, playtest manusia.

### Hollow Crown scan897 skeletal battle (19 Des 23:41, lokal belum deploy)
- Perintah Zulfan: skeletal sungguhan, DILARANG keras potong-potong gambar/slice rig. Rigby2D aset lama region potongan (arm_l/arm_r/head/torso) tetap mati, jangan dihidupkan. Spine runtime wajib lisensi editor, mesh Professional $379, jangan pakai tanpa izin beli. DragonBones MIT tapi author per hero editor eksternal.
- Solusi terpasang scan897: skeleton hierarki 11 tulang (hip>chest>head, upperArm>forearm x2, thigh>shin x2) FK + clip keyframe idle/walk/atk/skill/cast/ult/hit/death crossfade + inverse linear-blend skinning 1 pass custom filter Phaser 4.1 (Mesh2D baru 4.2) di tekstur figur UTUH, bobot jarak segmen tulang ternormalisasi. Ganti 6x Displacement v870, jalan mode ringan, squash/texture-swap mati, dash container tetap.
- QC: battle 1-1+1-2, 14 unit skin, 42 clip, 0 error baru, video qc-scan897/battle-skeletal-897.mp4, figur utuh tanpa celah. Kekurangan: artikulasi terbatas art tunggal, bind pose generik semua figur, lobby masih displacement, realme belum. Deploy hanya gas Zulfan.

## Scan898 — semua usulan referensi 19-20 Des 2026 (gas Zulfan 20 Des 08:53 WIB)
- 45 usulan utama (9 scan × 5, 19 Des 23:51–20 Des 07:51 WIB) + 9 cadangan diterapkan lokal sebagai modul aditif DOM "Season Chronicle" (Events lobby), state `save.scan898` aditif agar save lama terbaca; file scan898-core/part-a/part-b/part-c.js. Usulan scan 08:51 WIB ke atas TIDAK diterapkan — disimpan laporan besok pagi (koreksi Zulfan 08:56 WIB), scan jalan 24 jam.
- Penyesuaian aturan tetap: semua scroll satu layer landscape, tanpa potret kotak/bulet kuning/emoji/teks ultimate, NPC lokal dilabeli jujur (rival guild, arena setara, pinjaman raid), hadiah parsial/pity hitungan bukan persen, formasi acak simpan ke modeTeams846.
- QC: 54/54 fitur kebuka+klik, 51 aksi pertama jalan (3 guard benar: guest-story/dupe-essence/catchup-xp kosong pada save kaya), 0 error fitur, 0 request gagal, scene lama Roster/Summon/Shop/Guild/Arena/Labyrinth/Chapters/Quests/Battle skeletal utuh, lite aktif. Kekurangan jujur: fitur Chronicle panel teks dark-fantasy belum sekelas visual Epic Seven (tanpa figur blend), FPS headless 3 bukan bukti HP, realme C53 belum terbukti, belum deploy (live tetap scan894) menunggu gas terpisah.

## Saringan 20 repo game 3D @cryptowluha (gas Zulfan 20 Des 2026 09:04 WIB)
Sumber daftar postingan @cryptowluha 19 Des 2026; disaring lisensi resmi, GPU/desktop, risiko, kecocokan game web HTML5 HP realme C53 + VM Linux tanpa GPU. Tidak ada yang di-install saat saringan. Yang LOLOS wajib dipertimbangkan/dipakai pada tugas relevan, pin versi + atribusi lisensi, QC FPS HP asli.
### LOLOS — pakai pada tugas relevan
- PlayCanvas Engine (MIT, gratis komersial tanpa royalti, self-host npm; editor hosted privat berbayar, hindari): engine 3D web utama bila game/modul 3D browser, WebGL2 low-poly tekstur kecil. Rimba 3D, scene EMBERLINE/Last Lantern, modul Hollow opsional; migrasi penuh game lama tidak wajib.
- WaveFunctionCollapse port JS MIT (kchapelier/wavefunctioncollapse): generate map/dungeon/ruangan prosedural EMBERLINE/Last Lantern/Rimba/Hollow, grid kecil/offline + retry seed. Sampel/tiles bawaan repo asli BUKAN MIT, wajib tileset sendiri.
- camera-controls (MIT, Three.js): kamera orbit/pinch/pan sentuh lobby/battle/eksplorasi, cegah bentrok UI landscape, collider raycast hemat.
- Spark (MIT renderer Gaussian Splatting Three.js WebGL2): LOLOS bersyarat backdrop sinematik splat kecil SPZ/LOD + fallback mesh/2D, lisensi aset splat terpisah, wajib QC loading/FPS realme. Bukan pengganti karakter/collision/gameplay.
- AI Town (MIT): LOLOS terbatas pola/desain NPC memori/sosial lobby Hollow/desa Last Lantern saja. Jangan adopsi stack Convex+LLM live tanpa budget token, rate-limit, anti spam biaya.
- Godot MCP (MIT) + Bevy (MIT/Apache-2.0): LOLOS bersyarat proyek 3D BARU saja, bukan migrasi game yang sudah jalan. Godot MCP = eksekusi kode lokal, sandbox, pin versi, audit, jangan folder secret. Bevy compile Rust berat VM, bundle wasm besar, tanpa editor matang.
### SKIP — jangan install/pakai tanpa keputusan baru Zulfan + hardware/lisensi berubah
- UniRig MIT tapi CUDA >=8GB VRAM; HY-Motion/HunyuanWorld/Voyager lisensi Tencent eksklusi EU/UK/Korea + VRAM 24-80GB; Matrix-Game GPU 16-32GB streaming; FreeMoCap AGPL-3.0 desktop multi-webcam; CesiumJS Apache-2.0 tapi globe/maps bukan kebutuhan + ion komersial $149/bln; CARLA VRAM>=16GB/RAM32GB/disk225GB + lisensi Unreal royalti; Genesis World fisika robotik Python/GPU bukan game web; Unity MCP wajib Unity Editor desktop + risiko eksekusi kode; ioquake3 GPL-2.0 + aset Quake proprietary; Infinigen BSD-3 tapi Blender offline RAM~16GB/GPU, hasil berat HP; OBS GPL desktop rekaman saja, bukan komponen game.
- Klaim "studio game sekali tempel / dunia utuh hitungan jam" marketing, bukan bukti. Model AI gratis lisensi != gratis jalan: biaya GPU nyata. Lisensi kustom wilayah membatasi distribusi web global.

## Rimba Strike v6 — kritik Zulfan 20 Des 10:08-10:10 WIB (berlaku semua game sejenis)
- Kontrol jalan HP WAJIB analog stick sentuh-drag, bukan tombol arah pencetan: floating joystick mengikuti jempol di zona kiri-bawah (cermin bila left-hand), deadzone kecil (~6px), respon langsung, kecepatan proporsional, aim atas/bawah/diagonal dari vektor analog. Tombol aksi kanan besar (FIRE/JUMP r48, BOMB r38), multitouch jalan+tembak+lompat bersamaan wajib QC sentuh ukuran HP (CDP touch multitouch).
- Loading wajib sempurna: aset layar loading (poster/emblem) di-preload scene sebelumnya supaya tidak kotak/hilang; persen + jumlah file nyata; loaderror ditampilkan + retry; verifikasi semua tekstur wajib ada sebelum lanjut, jangan diam-diam lanjut dengan gambar hilang.
- Cutscene figur blend penuh tanpa kotak: tekstur transparan terverifikasi, aspek asli (jangan rasio hardcode), bayangan elips lembut di kaki, tanpa panel/kotak di belakang figur; audit semua panel cutscene/lobby/end.
- Obstacle/terrain dilarang blok warna polos (hijau pajangan): tanah/platform/obstacle wajib tekstur gambar asli menyatu (tileSprite art obstacle), audit semua elemen terrain/cover/dekor.
- Stage panjang, bukan pendek: Rimba v6 10 stage world 9.000-14.400px (traverse murni 33-53 dtk, main nyata 2-4 menit/stage: gelombang musuh, obstacle, checkpoint tengah, boss tiap stage HP naik). Laporkan panjang/durasi tiap stage sebagai bukti. Stage select lobby terkunci progresif, save lama dimigrasi.

## Kritik Zulfan 20 Des 2026 10:14 WIB — stage run-and-gun harus JAUH lebih panjang
- Rimba Strike v6 (world 9.000-14.400px, main nyata 2-4 menit/stage) tetap dinilai Zulfan terlalu pendek: "baru jalan bentar udh ketemu bos". Patokan baru: stage run-and-gun world >=32.000px, traverse murni >=118 detik, main nyata +-7-16 menit/stage, boss HANYA di ujung sesudah perjalanan panjang.
- Stage panjang wajib diisi sepanjang jalan: gelombang musuh berkala, obstacle/pit diskalakan proporsional panjang, POW/rescue, checkpoint berkala (Rimba v7: 4 checkpoint di 20/40/60/80% + medcrate tiap checkpoint), bukan sekadar world diperlebar kosong.
- QC stage panjang: buktikan boss TIDAK aktif di awal/tengah, checkpoint terpicu berurutan, laporkan panjang px + traverse detik + estimasi main nyata tiap stage. Estimasi durasi dinyatakan jujur sebagai hitungan, bukan playthrough penuh.
- Berlaku semua game stage/level sejenis, bukan cuma Rimba.

## Kritik Zulfan 20 Des 2026 11:48 WIB — Rimba v8 (berlaku semua game sejenis)
- Karakter run-and-gun jangan kebesaran: hero Rimba 147px -> 94px display (scale .48), hitbox ramping 25x73px dikunci tiap frame (frame animasi bisa me-reset body ke ukuran frame penuh), musuh/cover/spike/POW/dekor diperkecil proporsional. QC state wajib expose heroH + body W/H.
- Double jump ala Contra wajib game run-and-gun: tap JUMP lagi di udara = lompat kedua + somersault 360, reset saat mendarat, buffer/coyote tetap, QC buktikan jumps=2 + vy negatif + reset 0.
- Musuh dilarang ngebug muter-muter: runner arah komitmen (belok hanya hero >200px + cooldown 1,4 dtk, dekat hero lurus melewati, lompat bila nabrak cover), drone hover halus proporsional di depan hero (bukan bolak-balik threshold), turret bidik lerp ke hero (bukan goyang sine), kneel flip hysteresis >60px, hapus bob y akumulatif per frame. QC sampling arah musuh 3 dtk: flip arah <=1.
- Tanah tidak boleh hilang: tileSprite art (batu/barrier) punya celah transparan antar tile — wajib base tanah solid di bawah tekstur tile semua segmen/stage, QC screenshot HP buktikan strip tanah utuh tanpa background tembus.
- Background bersih (kritik Zulfan 20 Des 2026 11:50 WIB Hollow Chapter 9): shadow siluet/ring/panah/penanda terbakar di aset background/preview dilarang semua game; audit contact sheet semua background/skin/lobby, ganti aset bersih, bump cache.
- Hollow scan900 (kritik Zulfan 20 Des 2026 11:52 lobby pecah+berat): mode ringan jangan korbankan resolusi — skala render lite 0,85/antialias mati/roundPixels = pecah di HP. Perbaikan: skala lite 1,2 (normal 1,35, tinggi 1,6), antialias selalu, roundPixels mati, mipmap linear, canvas opaque, overlay dither + backdrop-filter mati, prestep throttle 20 frame, partikel lite seperempat tetap. Berlaku semua game: ringan dipotong dari compositing/partikel/filter/kerja per-frame, bukan ketajaman. QC screenshot semua scene 915x412, FPS headless swiftshader bukan bukti realme C53.

## Kritik Zulfan 20 Des 2026 11:56 WIB — Rimba v9 (berlaku semua game sejenis)
- Peluru musuh run-and-gun wajib bisa dihindari manusia di HP: kecepatan peluru biasa <=192px/dtk (boss <=228), interval tembak musuh >=2,4 dtk, telegraf >=450ms berupa kilau + garis bidik arah tembakan, bidikan tidak sempurna (offset acak), cap peluru musuh bersamaan <=13, gelombang spawn tidak menumpuk (step >=560px, musuh aktif <=6), hitbox hero kecil (20x67), invuln sesudah kena >=1,7 dtk. QC ukur kecepatan + jumlah peluru bersamaan nyata.
- Double jump Contra wajib terasa di sentuh HP, bukan cuma keyboard: eksekusi langsung saat pointerdown (bukan jump buffer yang bisa kelewat), zona sentuh JUMP ekstra besar (>=132px), tap kedua di udara = lompat kedua + somersault 360 terlihat, variable-jump cut tidak membunuh lompat kedua. QC wajib tap sentuh nyata 2x dan buktikan jumps=2 + vy negatif + rotasi berubah. Cache versi naik tiap deploy agar HP tidak menyajikan build lama.
- Buff senjata wajib benar-benar jalan dan terlihat: rescue POW memberi buff langsung (spread/rapid/laser bergilir), kapsul buff magnet ke hero, buff tidak hilang kena hit (hanya mati), HUD menulis BUFF, efek beda nyata (spread 5 arah, rapid interval 62ms, laser damage 3 menembus), peluru berwarna per buff. QC buktikan weapon berubah sesudah POW.

## Pengingat permanen Zulfan 20 Des 2026 12:02 WIB — hapus file game tidak berguna
- Tiap build/deploy game apa pun: audit folder/repo game, hapus file tidak terpakai runtime, duplikat, dan versi lama yang aman supaya game enteng dan storage tidak penuh.
- Ukur ukuran total sebelum/sesudah, laporkan selisihnya ke Zulfan.
- JANGAN hapus: file yang masih dirujuk runtime (cek referensi kode/manifest/loader dulu), preview/model patokan yang belum upload/deploy terverifikasi, proyek aktif/deadline berjalan, ts-spaces, venvs, catatan/link/QC kecil.
- Sesudah hapus wajib QC: game boot, semua scene/aset termuat, 0 request gagal, save lama terbaca; baru deploy. Satu aset hilang = GAGAL, pulihkan.

## Kritik Zulfan 20 Des 2026 12:01 WIB — Hollow battle penceng + berat (semua game)
- Figur battle wajib tegak lurus proporsional: amplitudo skeletal idle sangat kecil (pose scale idle <=0,3, aksi <=0,6 clip asal), badan tidak miring/melengkung terus, kaki napak. QC screenshot idle + video clip semua mode battle.
- Filter/shader per unit = pass render target per unit: mode ringan HP lemah hanya unit beraksi + giliran kini yang memakai filter (maks ~2 pass), unit idle figur utuh tegak statis, throttle update uniform, potong beban compositing/partikel/filter — resolusi render tidak diturunkan (scan900/902).
- File game tidak berguna hapus tiap build/deploy (perintah 12:02 WIB): audit file tak terpakai/duplikat/versi lama aman di folder/repo game, ukur sebelum/sesudah, laporkan; jangan hapus runtime/preview belum deploy/proyek aktif/ts-spaces/venvs; QC 0 request gagal sesudah hapus.
- Metode audit cleanup (20 Des 2026): folder aset yang namanya tidak dirujuk kode runtime sama sekali (grep path/nama folder di js/html/json) = kandidat hapus; hati-hati path dinamis template dan komentar yang menyebut nama folder (cardbg dipertahankan). File tak dirujuk tidak diunduh browser, jadi menghapusnya meringankan repo/deploy/storage, bukan FPS langsung — beban HP dipotong dari aset yang benar-benar dimuat. Bukti Hollow: 243,8MB dihapus, aset deploy 442MB→225MB, QC 0 request gagal, live terverifikasi.

## Repo QC GitHub dipakai semua game (perintah Zulfan 20 Des 2026 14:05 WIB)
- Stack QC wajib tiap build/preview/deploy semua game: Playwright
  (Apache-2.0) screenshot HP + console/request, pixelmatch (ISC)
  diff piksel vs baseline, jest-image-snapshot (Apache-2.0) atau
  BackstopJS (MIT, engine playwright) sebagai gate yang
  menggagalkan, Resemble.js (MIT, tua) cross-check di browser.
  Pin versi persis, install folder proyek `--ignore-scripts`,
  tanpa curl|bash/script install repo, baseline tidak auto-update.
  Bukti uji + versi: `~/workspace/qc-tools-2026-12-20/RESULTS.md`
  (identik 0%, regresi buatan 7,032% gagal di tiga lapis).
- Visual Regression Tracker (Apache-2.0) hanya bila Docker/server
  tersedia (VM ini tidak ada; client terbukti, server
  ECONNREFUSED) — jangan klaim jalan, review pakai Backstop report.
- IQA-PyTorch/pyiqa DILARANG gate rilis: PolyForm Noncommercial +
  torch berat; skor gambar pakai scikit-image SSIM/sharpness.
- Pola QA Claude-Code-Game-Studios (MIT) diambil tanpa salin
  massal: rencana QA + acceptance criteria sebelum build, bukti
  tes terstruktur + kondisi + sign-off, flake dikarantina
  berdata bukan dimaafkan, standar tes + regression test tiap bug
  fix + soak. Detail gerbang 446-453 `hollow-crown-visual-qc`,
  berlaku semua game.
