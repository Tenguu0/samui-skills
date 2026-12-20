---
name: hollow-crown-visual-qc
description: Gerbang QC visual Hollow Crown. Satu syarat gagal = GAGAL, perbaiki dan gate ulang, jangan preview/deploy. Screenshot asli dilihat sendiri berdampingan referensi Epic Seven + aset UR terbaik, didukung pixel diff dan skor gambar terukur.
---

# Hollow Crown Visual QC Gate

Teguran Zulfan 15 Des 2026 11:14–11:15 WIB: QC lama busuk karena meloloskan
berdasar fungsi jalan. Skill ini wajib dipakai tiap build/preview/deploy
Hollow Crown, bersama `epic-seven-reference`, `reference_first_game_rebuild`,
`webapp-testing` (Playwright screenshot/DOM/console), dan pola
`reel-skills-qa-gate` (otomatis + manual, FAIL diperbaiki lalu gate ulang,
jangan bilang done pada partial run).

## Gerbang: satu gagal = GAGAL

Tiap layar/aset hanya **LOLOS** bila SEMUA syarat terpenuhi:

1. Setara referensi Epic Seven (komposisi, hierarki, UI tepi, pusat bersih).
2. Blend penuh: figur dan background satu cahaya/scene. Potret tempelan,
   tepi stiker/cutout keras, halo outline, cahaya beda = GAGAL.
3. Proporsi dan grounding benar (kaki/kursi/meja kontak lantai, skala ruangan).
4. Wajah bebas UI; figur mengisi frame dinamis; tidak terpotong aneh.
5. Ikon terbaca di ukuran HP, satu bahasa visual premium, bukan emoji/anak-anak.
6. Teks utuh tidak terpotong, kontras terbaca, tidak coklat pastel.
7. Klik berfungsi, tidak macet; save lama terbaca; CP masuk akal per rarity.
8. 0 console error, 0 request gagal.
9. Loading hanya potret yang lolos gerbang blend penuh (UR/SSR terbaik).
   Potret gagal dikeluarkan dari loading, bukan ditoleransi.
10. Tanpa bulet-bulet kuning dan tanpa kotak-kotak dekoratif, di skill
    maupun di mana pun (perintah Zulfan 15 Des 2026 15:46 WIB: "bulet2
    kuning, kotak2, di skill atau di apapun itu gausah"). Ring/medali
    kuning-emas, lingkaran target/impact kuning, band/panel kotak
    tempelan, dan bingkai kotak dekoratif = GAGAL. UI fungsional yang
    memang perlu (bar HP/MP, tombol) dibuat menyatu dan premium, bukan
    kotak tempelan; penanda skill mengandalkan efek gambar asli + nama
    skill, bukan lingkaran/kotak.
11. Ikon skill lengkap dan jujur per jurus (perintah Zulfan 15 Des 2026
    15:47 WIB): normal attack ikon sama di dalam class yang sama, beda
    class beda ikon normal attack; ikon
    skill harus beda bila jurusnya beda, dan hanya boleh sama bila
    jurusnya memang sama. Audit pemetaan 400 skill: kelompokkan per
    jurus/efek yang benar-benar sama, tiap jurus beda wajib ikon gambar
    asli yang menggambarkan jurus itu (api ya api, air ya air), bukan
    motif generik yang diulang untuk jurus berbeda. Laporkan jumlah
    jurus unik vs jumlah ikon unik; selisih tanpa alasan jurus sama =
    GAGAL.
12. Bar HP/MP tidak ngejreng (koreksi Zulfan 15 Des 2026 15:48 WIB):
    warna bar dilembutkan, tidak neon/menyala berlebihan, tetap terbaca
    di HP dan perubahan HP/MP tetap jelas (segmen, angka, ghost drain,
    merah saat HP rendah boleh tegas secukupnya). Bar yang mencolok
    mengalahkan figur/efek skill = GAGAL.
13. Ultimate semua hero megah (perintah Zulfan 15 Des 2026 16:19 WIB):
    entrance + eksekusi ultimate tiap hero terasa besar dan mantap,
    efek berlapis banyak (motif utama jurus + ledakan/spark + partikel
    elemen + flash + guncangan kamera + jejak/afterimage figur), tetap
    tanpa bulet kuning/kotak dekoratif, tanpa tulisan ULTIMATE, nama
    skill gede font karakter, figur dan target tidak tertutup total
    sampai tidak terbaca. Ultimate yang cuma satu efek kecil/generik =
    GAGAL. Berlaku semua rarity, UR/SSR paling sinematik.
14. Lobby figur duduk tidak boleh regresi (teguran Zulfan 15 Des 2026
    16:29–16:30 WIB): lobby wajib figur utuh duduk di kursi mengelilingi
    meja, pose sendiri-sendiri tergantung sifat hero, kursi menopang,
    kaki napak, blend ruangan. Lobby yang balik jadi gambar/lukisan
    datar atau figur berdiri tempelan = GAGAL, walau layar lain lolos.
    Tiap versi baru wajib screenshot lobby portrait+landscape dan
    dibandingkan dengan versi terbaik sebelumnya sebelum preview.

15. Belajar sendiri tanpa menunggu teguran (teguran Zulfan 15 Des 2026
    23:04 WIB: "kamu kapan belajarnya si, belajar sendiri gabisa kah
    ngasih2 batasan ke qc gtu otomatis biar bikin game bagus?"): tiap
    kritik Zulfan diubah jadi syarat QC permanen di skill ini pada hari
    yang sama, dan builder wajib menurunkan syarat baru sendiri dari
    referensi sebelum preview. Menunggu Zulfan menemukan cacat yang
    sama kelasnya dua kali = GAGAL proses.
16. Tidak ada teks/elemen sisa (kasus teks hero Elara di summon v7.4,
    23:03 WIB): tiap layar diaudit elemen per elemen — teks, label,
    nama hero, quote, panel, ikon — semuanya harus punya fungsi di
    layar itu. Teks sisa versi lama, nama hero yang tidak relevan,
    label campur bahasa, panel lama yang tidak menyatu gaya layar =
    GAGAL. Audit dilakukan dari screenshot akhir, bukan dari niat kode.
17. Figur utama tidak terpotong frame (kasus sayap angel v7.4): figur
    fokus layar (angel summon, hero lobby, cut-in) wajib utuh dalam
    frame termasuk sayap/senjata/rambut, kecuali crop sinematik yang
    disengaja dan terlihat disengaja. Terpotong tepi generate = GAGAL,
    generate ulang dengan ruang napas.
18. Tombol pas objeknya: tombol yang secara konsep menempel objek
    (telapak tangan angel, pintu, peti) wajib benar-benar sejajar
    objek itu di kedua orientasi, dibuktikan screenshot. Melayang
    dekat-dekat saja = GAGAL.
19. Interaksi terbukti, bukan diklaim: fitur sentuh/klik/hover/idle
    wajib dibuktikan video interaksi nyata (tap memicu reaksi, idle
    bergerak), bukan screenshot diam. Klaim interaktif tanpa video =
    BELUM-LOLOS.
20. Warna/efek sesuai makna: efek rarity, elemen, dan status wajib
    konsisten satu pemetaan di semua layar (summon UR merah, SSR
    kuning, SR ungu, R biru, N abu-abu) dan terbukti per varian,
    bukan satu contoh.
21. Tidak ada default tersisa (perintah Zulfan 15 Des 2026 23:08 WIB:
    "yg default2 ganti semua, build yg bener biar bagus layak main
    gamenya"): tombol, panel, ikon, font, warna, dan elemen UI bawaan
    framework/default hijau/polos wajib diganti desain premium tema
    Hollow Crown di semua bar. Satu elemen default terlihat = GAGAL.
    Standar akhir: game layak main dan layak ditunjukkan, bukan demo.
22. Efek wajib tool/engine sungguhan tanpa disuruh (kritik Zulfan
    15 Des 2026 23:38 WIB efek cahaya summon jelek, minta cari tool):
    efek visual utama (cahaya summon, ultimate, skill, transisi)
    wajib memakai engine sungguhan — shader WebGL/Phaser pipeline
    (postFX bloom/glow, custom fragment shader god rays), partikel
    engine, atau tool efek lain yang terbukti jalan — bukan overlay
    warna polos/rectangle alpha buatan sendiri. Builder mencari dan
    menerapkan tool-nya proaktif tanpa menunggu Zulfan menyuruh,
    melaporkan tool yang benar-benar kepakai, dan membuktikan efek
    bergerak di video. Overlay polos sebagai efek utama = GAGAL.
22. Efek wajib tool/engine sungguhan tanpa disuruh (teguran Zulfan
    15 Des 2026 23:38 WIB: "Kok ya ttep aj minta disruh nyari efek"):
    cahaya, partikel, skill, ultimate, summon, transisi, dan gerakan
    figur tidak boleh overlay warna polos/geser gambar buatan sendiri.
    Builder wajib riset dan memakai tool/engine efek yang benar
    (shader, partikel, Rigby2D, sprite efek asli) dari awal, sebelum
    Zulfan menegur. Efek polos yang lolos preview = GAGAL proses.

Satu syarat gagal = item GAGAL. Perbaiki, screenshot ulang, gate ulang.
Jangan preview/deploy selama masih ada GAGAL. Jangan klaim selesai pada
partial run.

## Gerbang mesin wajib (15 Des 2026 16:31 WIB)

Zulfan: "Cari QC yg bagus lah, yg bner, QC mu dri kemarin ttep aj kek tai".
Sejak itu builder **dilarang menyatakan LOLOS** tanpa output skrip
deterministik + tabel per item. Skrip:
`~/workspace/hackathons/rpg/hollow-crown-rebuild/tools-qc/qc_gate.py`
(riset tool + batas jujur di `tools-qc/README.md`, bukti kasus gagal nyata
di `tools-qc/SELFTEST-REPORT.md`).

```bash
cd ~/workspace/hackathons/rpg/hollow-crown-rebuild
export PYTHONPATH=/home/hatch/.local/lib/python3.12/site-packages
python3 tools-qc/qc_gate.py screen --type lobby|battle|ultimate \
  --image <screenshot> --baseline <screenshot versi terbaik layar sama> \
  --manual <checklist mata json>
python3 tools-qc/qc_gate.py icons --manifest <manifest> \
  --icons-dir assets/skill-icons --min-unique <grup jurus> \
  --sheet <contact sheet> --cols 20 --rows 12
python3 tools-qc/qc_gate.py video --video <video battle> --type ultimate
python3 tools-qc/qc_gate.py selftest   # wajib PASS sebelum gate dipakai
```

- Exit `1` GAGAL, exit `2` BELUM-LOLOS (manual mata belum lengkap),
  exit `0` LOLOS. Preview/deploy hanya exit 0.
- Yang tertangkap mesin: bulet kuning (HSV+circularity, ≥24px screenshot,
  ≥18px ikon), band kotak cut-in (pasangan garis Hough >55% lebar),
  proxy regresi lobby datar/bust (nonwarm strip bawah >0,04 atau densitas
  tepi pita 75–90% >0,11), duplikasi ikon (manifest motif/signature +
  dhash file/contact sheet, unik <85% atau cluster terbesar >2% = GAGAL),
  bar neon >1% piksel, pixel diff/SSIM baseline, frame video hitam/beku.
- Threshold terkalibrasi kasus nyata: lobby v6.5 nonwarm 0,318 edge 0,152
  GAGAL vs referensi 0,009/0,080; ultimate v6.4 ring kuning 50px
  circularity 0,87 + band y140–281 GAGAL; manifest ikon v6.4 27 motif
  untuk 218 jurus GAGAL; contact sheet ikon v6.5 masih 3 bulet kuning
  GAGAL (sesuai mata Zulfan). Mengubah threshold wajib selftest ulang.
- Baseline regresi per layar wajib: screenshot portrait+landscape versi
  terbaik yang pernah dilihat Zulfan, layar sama, tiap versi baru
  dibandingkan. Tanpa `--baseline`, regresi dianggap belum terbukti.
- Angka saja tidak cukup: checklist manual mata
  (`tools-qc/manual-checklist-template.json`) wajib lengkap — reviewer,
  bukti screenshot berdampingan referensi Epic Seven, semua item syarat
  relevan `true` hanya bila benar-benar dilihat. Tanpa itu verdict
  BELUM-LOLOS walau otomatis bersih.
- Tool ditolak gate utama: pyiqa (PolyForm Noncommercial), piq/LPIPS
  (PyTorch berat tanpa GPU), BackstopJS (tidak terawat sejak 2024),
  odiff (binary baru, kecepatan bukan masalah), SaaS berbayar.
  OCR tesseract tidak terpasang; jangan klaim OCR.

## Cara menjalankan

1. Baca skill referensi sampai habis; lihat screenshot referensi
   `~/workspace/epic-seven-reference-shots/` dan aset internal terbaik
   (potret UR) sebelum menilai.
2. Screenshot asli Playwright portrait 390x844 + landscape 907x510 semua
   layar core + tiap potret loading. Simpan di `v<NN>-evidence/`.
3. Lihat tiap screenshot sendiri (`muse.read`), bandingkan berdampingan
   dengan referensi dan potret UR. Nilai per item LOLOS/GAGAL + alasan.
   Angka tool hanya pendukung; keputusan akhir visual berdampingan.
4. Pixel diff terukur vs baseline versi sebelumnya (numpy/PIL):
   persen piksel berubah + diff image disimpan. Layar yang seharusnya
   tidak berubah tetapi diff besar = regresi, GAGAL sampai dijelaskan.
   Baseline layar core disimpan di repo `tools-v<NN>/baseline/`.
5. Skor kualitas gambar (scikit-image, `PYTHONPATH=/home/hatch/.local/lib/python3.12/site-packages`):
   SSIM potret loading vs sumber UR terbaik, sharpness (variance of
   Laplacian), colorfulness, edge-halo ratio di tepi figur. piq hanya bila
   benar-benar terpasang dan terbukti jalan; jangan klaim tool yang tidak
   terbukti. Jangan pakai pyiqa noncommercial untuk gate utama.
6. Contact sheet perbandingan: referensi | versi lama | versi baru,
   per layar/aset yang diubah.

## Threshold pendukung (bukan pengganti mata)

- Console error / request gagal: 0.
- Pixel diff layar tak berubah: < 2% piksel berubah (di luar animasi/partikel).
- SSIM splash vs sumber full-frame UR: dilaporkan, bukan gate tunggal;
  crop/grade wajar menurunkan SSIM, tempelan tidak terdeteksi SSIM saja.
- Sharpness potret loading: tidak jauh di bawah potret UR terbaik
  (laporkan rasio; < 0,45x = periksa visual ulang, cenderung GAGAL).
- Edge-halo: tepi figur tidak boleh punya outline terang keras yang
  terlihat di screenshot HP; angka pendukung, mata yang memutuskan.

## Format laporan wajib

```
QC GATE v<NN>: LOLOS/GAGAL
otomatis: console 0, request gagal 0, pixel diff ..., SSIM/sharpness ...
manual visual: X lolos, Y gagal, Z perbaikan
| Item | Putusan | Alasan + bukti screenshot |
| ...  | LOLOS/GAGAL | ... |
verdict: preview/deploy hanya bila semua LOLOS
```

Laporan akhir tampilkan tabel QC per layar/aset, jumlah lolos/gagal/
perbaikan, bukti contact sheet, dan output tool yang benar-benar jalan.
Bila masih ada gagal, jangan klaim selesai.

23. Ultimate tanpa potongan pinggir (16 Des 2026 23:04 WIB): tidak ada
    garis lurus vertikal/horizontal/diagonal keras dari tepi aset,
    clip segitiga, atau cutout; tepi dissolve/feather blend ke baji
    dan gameplay. Satu potongan terlihat = GAGAL.
24. Tiap ultimate beda (16 Des 2026 23:07 WIB): entrance/efek tiap
    hero sesuai jurus dan elemennya, bukan satu template generik.
25. Ultimate kedua UR tanpa nama (16 Des 2026 23:07 WIB): hanya potret
    berteriak + efek khas ultimate masing-masing UR (motif beda tiap
    UR), tanpa nama ultimate/karakter/teks apa pun.
26. Node Chapters berjauhan (17 Des 2026 01:11 WIB): node stage/chapter
    tersebar jauh mengikuti pola lengkung tidak beraturan seperti garis
    hijau + lingkaran merah screenshot Zulfan, antar-chapter jeda ekstra,
    jejak kaki mengikuti kurva melewati tiap node. Node rapat berbaris
    di bawah = GAGAL.
27. Emoji nol (17 Des 2026 01:54 WIB): tidak ada emoji berwarna tampil
    di layar mana pun (material, lock, energy, hunt, labyrinth, potion,
    dll). Semua ikon = gambar generate tool dark fantasy. Audit otomatis:
    grep emoji berwarna di main.js + data/*.json = 0 di luar komentar.
28. Tombol tidak numpuk (17 Des 2026 01:56 WIB): plate tombol generate
    tidak boleh lebih lebar dari kotak tombolnya sampai menimpa tombol
    sebelah (guild/arena kasusnya). QC otomatis per scene: bounding box
    semua plate tombol tidak saling overlap.
29. Boss di dalam bar (17 Des 2026 01:59 WIB): potret boss bar stage
    (Labyrinth/Hunt/Spire/Expedition) besar kepala+badan TAPI seluruhnya
    di dalam bar, tidak keluar tepi kanan/atas/bawah bar.
30. Referensi UI RPG (search 17 Des 2026, Epic Seven + mobile UI best
    practice): satu aksi utama dominan per layar; ikon sama = makna sama
    di semua layar, ikon unik mekanik baru wajib label; resource di top
    bar, tab jelas, grid inventory ikon+qty+rarity; tombol berjarak,
    hit area tidak saling overlap; teks terbaca di HP, hierarki jelas.
31. Elemen nyasar: figur/ikon/tombol tanpa fungsi di layar itu = GAGAL
    (kasus figur Rallying Cry, emoji material). Audit screenshot akhir
    elemen per elemen sebelum preview.
32. Full review wajib: preview ke Zulfan = contact sheet 2-3 gambar
    atau lebih, semua layar sampai dalam-dalamnya (panel/modal/detail),
    bukan potongan sebagian.
33. Safe area + rasio ekstrem (scan 17 Des 2026): tidak ada tombol/
    teks penting di bawah notch/punch-hole/gesture bar; padding dari
    inset sistem (`env(safe-area-inset-*)`), bukan hardcode satu HP.
    Screenshot wajib di rasio tersempit dan terlebar yang didukung
    (landscape 16:9 sampai 21:9) — konten tidak terpotong/melar,
    background cover/contain disengaja. Sumber:
    https://www.mbuilds.studio/writing/mobile-ui-standards
    https://quality-assurance.cc/en/blog/layout-testing-different-screens-09-07/
34. Target sentuh terukur (scan 17 Des 2026): area aktif tombol
    minimal 48dp Android (44pt iOS), jarak antar target ≥8px,
    area aktif = plate yang terlihat (tepi plate ikut berfungsi,
    lapisan aktif tidak menimpa tetangga — melengkapi gerbang 28).
    Tap dibuktikan di tengah dan tepi tombol pada screenshot/video.
35. Stress teks + kontras terukur (scan 17 Des 2026): tiap layar
    diuji dengan nama hero/item terpanjang, angka terbesar
    (stack 9.999, gold jutaan), dan skala font besar — teks penting
    wrap, tidak ellipsis/clip/overlap; label tombol tidak kehilangan
    aksi/biaya karena terpotong. Kontras teks normal ≥4,5:1,
    teks besar/ikon kontrol ≥3:1, diukur bukan dikira. Angka qty/
    currency tabular supaya lebar tidak lompat saat berubah.
36. Kelengkapan state elemen (scan 17 Des 2026): tiap tombol/panel/
    kartu didesain dan di-screenshot semua state-nya — normal,
    pressed, disabled + alasan, locked + cara membuka (gembok saja
    = GAGAL), selected, new, mampu/tidak mampu beli, kosong, penuh,
    loading, error. State quest/item terbaca dari bentuk+warna
    sebelum label dibaca; delta stat equip wajib angka bertanda +
    label, bukan warna saja.
37. Grounding bayangan kontak (scan 17 Des 2026): figur berdiri/
    duduk wajib bayangan kontak di titik sentuh kaki/kursi, multiply
    (lantai tembus terlihat, sedikit biru shade), bukan hitam pekat
    dan bukan oval kuning; pivot figur bottom-center di antara kaki
    supaya skala/posisi tidak melayang saat ganti figur. Aset figur
    tidak membawa bayangan cast terbakar yang dobel dengan bayangan
    engine. Cek dua lantai (terang + gelap): sisa patch abu/fringe
    terang di bawah kaki = GAGAL. Sumber:
    https://www.spritecook.ai/blog/2d-sprite-shadows-blob-drop-skewed
    https://www.promptzone.com/visualailab/keep-cast-shadows-separate-from-game-sprites-1bd3
38. Determinisme visual regression (scan 17 Des 2026): screenshot
    gate diambil dengan animasi dimatikan/dibekukan, viewport +
    deviceScaleFactor + font dipin, konten dinamis (timer, counter
    hidup, partikel acak) di-mask — bukan threshold dilonggarkan
    untuk seluruh layar. Baseline TIDAK pernah auto-update: baseline
    baru hanya sesudah mata melihat diff image dan alasan perubahan
    dicatat; threshold per layar (layar statis ketat, layar efek
    longgar dengan alasan tertulis). Sumber:
    https://ui.qa-practice.dev/labs/visual-regression-strategy
39. Kejujuran badge + anggaran modal (scan 17 Des 2026): red dot/
    badge hanya tampil bila benar ada yang bisa diklaim/dilihat,
    merambat ke tab/menu induk, hilang seketika sesudah klaim —
    badge bohong = GAGAL. Modal login maks 3 berurutan per sesi,
    semua tutup satu tap, layar pertama selalu lobby bukan shop;
    tidak ada pop-up shop sesudah kalah battle.
40. Stress data bag/quest/shop (scan 17 Des 2026): QC layar daftar
    wajib data ekstrem, bukan data contoh rapi — bag penuh, filter
    kosong, item terkunci, stack maks, quest semua siap klaim +
    semua selesai, saldo 0 dan saldo sangat besar, harga tidak
    terjangkau. Sesudah sort/filter/equip/klaim, posisi scroll dan
    pilihan pemain tidak hilang tanpa penjelasan.
41. Fotosensitivitas flash (scan 17 Des 2026 03:51 WIB, Xbox XAG 118):
    tidak ada >3 flash per detik di video ultimate/summon/battle
    terburuk (efek bertumpuk), flash luminansi/red jenuh tidak
    menutupi ≥20% layar berulang; periksa dari rekaman video asli,
    bukan niat kode. Setting kurangi flash wajib ada dan benar-benar
    menurunkan kontras/area/frekuensi. Sumber:
    https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-118-photosensitivity
42. Simulasi buta warna di screenshot asli (scan 17 Des 2026):
    tiap layar kunci dilihat dalam simulasi protanopia,
    deuteranopia, tritanopia, dan grayscale — rarity, elemen,
    status buff/debuff, HP rendah, dan state quest tetap bisa
    dibedakan dari bentuk/ikon/label, bukan warna saja. Palet di
    file desain tidak cukup; yang diuji screenshot jadi. Sumber:
    https://ai.szolotov.com/plugins/gamedev/game-accessibility-pass/
43. Kontrak layer/z-order (scan 17 Des 2026): satu skala layer
    bernama (background < figur < HUD < panel < modal < konfirmasi
    dari modal < toast/tooltip), tanpa angka ajaib 9999 di titik
    pakai. Modal yang dibuka dari modal wajib di atas induknya dan
    bisa ditutup; toast tidak memblokir tap tombol di bawahnya;
    tooltip status di atas panel. Audit jebakan stacking context
    (ancestor transform/opacity/filter) — screenshot menunjukkan
    gejala, DOM menunjukkan sebabnya. Sumber:
    https://design-agent.dev/blog/2026-10-27-z-index-stacking-contexts-computable-contract/
    https://www.frontend.beauty/learn/css/stacking-contexts-and-z-index
44. Angka damage & feedback terbaca (scan 17 Des 2026): angka
    damage/heal/crit dibatasi jumlah tampil bersamaan (AoE digabung
    atau diurutkan), crit beda ukuran/bentuk bukan warna saja,
    angka tidak menutupi wajah figur dan bar HP/MP, tetap terbaca
    di speed x3 dan saat repeat/auto. Feedback yang menenggelamkan
    figur = GAGAL.
45. Interupsi & pemulihan (scan 17 Des 2026 04:51 WIB): telepon
    masuk, kunci layar, pindah app, app dibunuh Android di
    background, balik sesudah lama — game kembali ke state yang
    sama atau pause yang jelas, audio pulih (tidak bisu sesudah
    telepon), timer/energy tidak jalan diam-diam di background,
    tidak ada softlock tombol Continue. Diuji di momen canggung:
    tengah battle, tengah summon, tengah loading, tepat saat
    saving — bukan cuma di lobby. Sumber:
    https://kelinacowellqa.github.io/Manual-QA-Portfolio-Kelina-Cowell/articles/mobile-game-qa-checklist.html
    https://brainwavegameverse.com/blogs/mobile-game-testing-checklist
46. Save korup/penuh/versi lama (scan 17 Des 2026): save rusak,
    storage penuh saat menulis, dan save versi lama diuji sengaja —
    game menjelaskan apa yang terjadi dan menawarkan jalur pulih
    (.bak terakhir, export/import kode), tidak pernah menimpa
    progres diam-diam dan tidak crash loop. Migrasi save lama
    bertahap per versi dan terbukti dari save asli versi
    sebelumnya, bukan save contoh baru. Sumber:
    http://cloudspress.com/indie-game-qa-checklist-what-to-test-before-release-in-2026/
    https://cassette.gg/blog/browser-game-saves-that-last
47. Kejujuran ramalan battle (scan 17 Des 2026): angka niat musuh
    dan ramalan damage/KO/resist yang ditampilkan wajib sama
    dengan hasil resolve asli (sesudah semua modifier), dihitung
    dry-run tanpa mengubah state, RNG, cooldown, atau urutan
    giliran. Membatalkan pilihan skill/target tidak memakan
    resource apa pun. Ramalan yang meleset dari kejadian = GAGAL,
    sama kelasnya dengan badge bohong (gerbang 39). Sumber:
    https://aigamedev.ai/tutorials/damage-preview-in-games/
    https://ignarts.dev/blog/slay-the-spire-enemy-intents
48. Kegagalan unduh & storage (scan 17 Des 2026): unduhan paket
    aset terputus bisa dilanjut (resume), paket korup ketahuan
    checksum dan diunduh ulang, storage penuh gagal dengan pesan
    jelas tanpa merusak save, paket yang belum terunduh tampil
    sebagai placeholder blend + tombol unduh berukuran MB — bukan
    layar kosong, kotak polos, atau figur hilang. Hapus cache/
    paket tidak pernah menyentuh save. Sumber:
    https://phoneplayers.com/articles/phone-storage-mobile-games
    http://cloudspress.com/indie-game-qa-checklist-what-to-test-before-release-in-2026/
49. Zona jempol landscape (scan 17 Des 2026 05:51 WIB): aksi utama
    dan sering dipakai di sudut bawah kiri/kanan (jangkauan jempol
    dua tangan), status/info yang hanya dibaca di tepi atas,
    tengah-atas layar tanpa elemen interaktif, aksi destruktif/
    mahal (hapus, beli diamond, reset) jauh dari aksi sering dan
    selalu konfirmasi. Tombol utama yang memaksa ganti grip atau
    menjangkau sudut atas jauh = GAGAL. Diuji dengan peta zona di
    atas screenshot landscape asli, bukan perkiraan. Sumber:
    https://www.floow.design/blog/how-to-make-a-game-app-ui
    https://egmatic.com/blog/mobile-game-touch-controls-design-for-thumbs
50. Pseudo-localization (scan 17 Des 2026): sebelum bahasa kedua
    masuk, jalankan mode teks palsu — semua string dipanjangkan
    (label pendek bisa 200–300%), diberi aksen dan kurung penanda
    awal/akhir — di semua layar kunci. String yang tidak berubah
    = hardcoded tidak lewat string table = GAGAL; kurung terpotong
    = container kekecilan = GAGAL; glyph aksen jadi tofu/kotak =
    font tidak lengkap = GAGAL. Lolos pseudo bukan jaminan
    terjemahan asli muat — bahasa asli tetap diuji sendiri.
    Sumber: http://qapractices.com/documentation/localization-testing-for-games/
    https://www.smartcat.com/guides/guide-catch-localization-bugs-before-release/
51. Matriks konfigurasi ekstrem (scan 17 Des 2026): cacat visual
    lahir dari kombinasi, bukan satu faktor — uji sel gabungan
    yang masuk akal (layar terkecil × nama/teks terpanjang ×
    ukuran teks terbesar yang didukung × notch/safe-area ×
    background lobby paling terang dan paling gelap), bukan tiap
    faktor sendirian. Pilih ±12 sel yang menutup ekstrem dan
    pasangan berisiko; satu sel gagal = GAGAL untuk layar itu.
    Sumber: https://ramongomessilva.com.br/blog/testing-apps-on-many-devices-with-ai
52. Feedback sentuh instan + miss aman (scan 17 Des 2026): setiap
    tombol berubah state visual seketika saat disentuh (pressed/
    scale/cahaya) sebelum aksi selesai, area hit lebih besar dari
    ikon gambarnya dan tidak tumpang tindih tetangga, tap meleset
    jatuh ke ruang kosong — bukan memicu tombol sebelah. Tombol
    tanpa feedback sampai layar berganti, atau miss yang menekan
    aksi mahal/destruktif, = GAGAL. Sumber:
    https://www.floow.design/blog/how-to-make-a-game-app-ui
    https://egmatic.com/blog/mobile-game-touch-controls-design-for-thumbs
53. Frame pacing + soak termal (scan 17 Des 2026 06:51 WIB): yang diukur
    P95/P99 frame time dan spike terburuk, bukan FPS rata-rata — rata-rata
    60 dengan spike 100ms tetap terasa patah = GAGAL. Sesi soak 15–30 menit
    di HP kentang (realme C53): FPS akhir sesi tidak runtuh karena thermal
    throttling, drain baterai per jam dilaporkan, menu/lobby tidak render
    efek berat tanpa cap. Sumber:
    https://gametc.org/mobile-and-cloud-qa-latency-battery-thermal-profiling.html
    https://quality-assurance.cc/en/blog/performance-mobile-game-7-metrics/
54. Audio terukur (scan 17 Des 2026): loudness satu target per jenis suara
    (BGM loop integrated, SFX one-shot momentary, UI lebih pelan), true
    peak ≤ -1 dBTP, loop BGM tanpa klik/pop di titik sambung, diukur ulang
    sesudah konversi format dan didengar di dalam game — file sumber saja
    tidak cukup. Suara satu jenis jauh lebih keras dari saudaranya, loop
    yang menyentak tiap putaran, atau clipping di momen tersibuk = GAGAL.
    Sumber:
    https://blog.pnscripts.com/game-sound-effects-loudness-true-peak-and-seamless-loops
55. Kurangi gerak (scan 17 Des 2026, Xbox XAG 117): setting kurangi gerak
    wajib mengendalikan camera shake battle/ultimate, parallax/gerak
    background lobby, dan gerak UI yang tidak diminta pemain — slider atau
    toggle yang terbukti menurunkan amplitudo di video, bukan label saja.
    Melengkapi gerbang 41 (flash): flash dan gerak adalah dua pemicu
    berbeda. Sumber:
    https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117
56. Soak memori + cold start (scan 17 Des 2026): loop pindah scene
    (lobby→battle→summon→bag→lobby) 30 menit tanpa memori naik monoton
    (leak scene/aset tidak dilepas = GAGAL), cold start sampai layar bisa
    di-tap terukur di HP kentang dan dilaporkan angkanya, waktu muat per
    layar ada anggarannya. Crash/OOM di tengah soak = GAGAL walau semua
    screenshot diam lolos. Sumber:
    https://quality-assurance.cc/en/blog/performance-mobile-game-7-metrics/
57. Layout shift nol (scan 17 Des 2026 07:51 WIB): elemen tidak lompat
    saat aset/font selesai muat; ruang gambar/tombol direservasi
    sebelum aset datang, screenshot diambil saat loading dan sesudah
    — posisi tombol/teks sama. Tombol yang bergeser tepat saat
    di-tap = GAGAL. Sumber:
    https://bugnet.io/blog/how-to-catch-ui-bugs-before-release
58. Squint test hierarki (scan 17 Des 2026): screenshot diperkecil/
    di-blur — satu aksi utama dan fokal figur tetap terbaca, tidak
    ada dua elemen sama dominan berebut. Hierarki hilang saat
    diperkecil = GAGAL. Sumber:
    https://skillmd.com/skills/dimmkirr/visual-qa
59. Grid + optical centering (scan 17 Des 2026): tepi elemen sejajar
    grid yang sama, gap konsisten, teks tombol center optik (bukan
    matematis semata), teks tidak menempel tepi container (napas
    minimal). Elemen melayang di luar grid tanpa alasan = GAGAL.
    Sumber: https://skillmd.com/skills/dimmkirr/visual-qa
60. Prompt input basi (scan 17 Des 2026): ganti metode input
    (sentuh/keyboard) tidak menyisakan prompt lama yang salah;
    bila navigasi keyboard bisa dipakai, fokus terlihat jelas dan
    urutannya masuk akal. Prompt basi/fokus tak terlihat = GAGAL.
    Sumber: https://bugnet.io/blog/how-to-catch-ui-bugs-before-release
61. Undo vs konfirmasi (scan 17 Des 2026 08:51 WIB): aksi yang bisa
    dibalikkan memakai undo ~5 detik sesudah aksi, bukan dialog
    konfirmasi; aksi irreversible/mahal/destruktif wajib konfirmasi
    yang menamai akibatnya, label tombol menyebut objek + akibat
    (bukan "OK"/"Yes"), dan tombol destruktif tidak di posisi tombol
    rutin/utama. Konfirmasi generik untuk semua hal sampai pemain
    klik buta = GAGAL. Sumber:
    https://www.i80.com/gdd/viewer?f=gdd_ux.md
    https://growthshuttle.com/design-patterns-prevent-accidental-taps/
62. Haptic berkosakata (scan 17 Des 2026): getar hanya penguat
    peristiwa (sukses, peringatan, destruktif, batas/snap beda pola),
    informasi yang sama wajib tetap terlihat/terdengar tanpa getar,
    ada setting mematikan haptic, dan tap biasa tidak bergetar.
    Haptic sebagai satu-satunya penanda = GAGAL.
63. Token timing gerak (scan 17 Des 2026): feedback visual pertama
    ≤100ms sesudah tap, pressed 80–120ms, modal/panel masuk
    200–320ms, durasi keluar ~75% durasi masuk, stagger daftar total
    ≤800ms, tidak ada pulsasi/animasi berulang tanpa henti di elemen
    diam, animasi UI hanya transform/opacity (bukan layout).
    Entrance memakai ease-out, exit ease-in; kebalik = terasa macet.
    Sumber: https://gamblehub.io/wiki/ux/animation-timing/
    https://skillmd.com/skills/jpoindexter/interaction-and-motion
64. Error + progres jujur (scan 17 Des 2026): pesan error menyebut
    apa yang terjadi + langkah berikutnya dalam kata pemain, state/
    pilihan/input pemain tidak hilang karena error; operasi >400ms
    menampilkan indikator, >1 detik menampilkan progres dan tombol
    batal bila bisa dibatalkan; submit/aksi yang sama diblokir
    selama proses berjalan (tidak dobel potong energy/diamond).
    Diam tanpa indikator sampai pemain tap ulang = GAGAL.
65. Nine-slice + atlas bleeding (scan 17 Des 2026 09:51 WIB): panel/tombol
    yang ukurannya berubah wajib nine-slice — sudut tidak oval/blur/radius
    berubah, daerah stretch tanpa seam/repeat aneh, ikon/avatar fixed-size
    tidak ikut stretch bersama panel. Atlas sprite padding ≥2px (4–8px bila
    mipmap) supaya piksel tetangga tidak bocor; diuji di ukuran tampil
    terkecil dan terbesar. Sumber:
    https://blog.vberai.com/blog/game-ui-nine-slice-scalable-panel-handoff-2026
    https://novasolutions.technology/games-development/services/2d-art/2d-sprite-atlas-creation.html
66. Tes siluet ikon (scan 17 Des 2026): tiap set ikon (skill/item/material)
    diisi hitam pekat 100% dan dilihat di ukuran tampil asli berdampingan
    satu set — identitas harus terbaca dari siluet + lubang dalam saja,
    bukan warna/detail; grayscale screenshot bag tetap bisa dibedakan;
    dua ikon paling mirip bisa dibedakan pemain baru <1 detik. Ikon yang
    hanya beda warna/detail halus = GAGAL. Sumber:
    https://blog.makko.ai/item-icons-that-read-small/
    https://blog.makko.ai/game-icons-that-read-small/
67. Reset harian + zona waktu (scan 17 Des 2026): kebijakan waktu tertulis
    satu (reset quest/energy/shop jam berapa, zona apa, mingguan hari apa)
    dan ditampilkan ke pemain; diuji lintas tengah malam saat app terbuka
    dan background, ganti zona waktu, jam HP dimajukan/dimundurkan —
    tidak ada dobel klaim, countdown negatif, streak putus padahal login,
    atau reset diam-diam di tengah battle/summon. Sumber:
    https://testermob.com/blogs/testing-time-zones-clock-changes-daily-resets-closed-test
    https://spielerando.com/en/wiki/casual-daily-craft-quest-day-edge
68. Konsistensi frame sprite sheet (scan 17 Des 2026): semua frame satu
    animasi ukuran sel persis sama (union crop), pivot di titik yang sama,
    gutter transparan antar sel, urutan sel = urutan putar, dimensi sheet
    = sel × kolom/baris persis. Frame terpotong lebih rapat dari saudaranya
    (jitter 1px), pivot geser, atau smear kolom terakhir = GAGAL. Sumber:
    https://dev.to/gifable/a-sprite-sheet-is-nine-decisions-not-one-export-button-1ag8
69. Version skew deploy web (scan 17 Des 2026 10:51 WIB): HTML lama dari
    cache/service worker yang menunjuk chunk JS terhapus = layar putih
    sesudah deploy. HTML network-first, nama cache berversi dan
    dibersihkan saat activate, sw.js tanpa cache panjang, nomor versi
    tampil di Settings dan cocok build yang dideploy. Diuji dari profil
    browser lama yang pernah membuka versi sebelumnya, bukan incognito
    bersih. Sumber:
    https://aitoolsguidebook.com/en/articles/service-worker-serves-stale-after-deploy/
    https://www.vidabug.com/learn/pwa-stale-cache-old-interface
70. Banding gradien gelap (scan 17 Des 2026): background/panel gelap
    rawan garis kontur 8-bit; wajib dither halus (noise di bawah satu
    langkah warna) di tahap akhir shader/canvas, diuji pada area
    gradien terluas di HP kentang. Garis cincin terlihat = GAGAL,
    grain kasar yang terlihat sebagai tekstur juga GAGAL. Sumber:
    https://devlyo.com/blog/why-your-gradient-has-stripes-and-the-one-line-fix
    https://gradients.sh/blog/gradient-banding
71. Tombol Back Android (scan 17 Des 2026): back/gesture sistem
    menutup modal teratas dulu, lalu mundur satu layar, dan hanya
    keluar dari lobby. Modal tanpa entri history/close-request yang
    membuat back keluar game atau melompati layar = GAGAL. Diuji
    tumpukan modal 3 lapis + back beruntun sampai lobby. Sumber:
    https://www.htmltoapp.net/utilities/android-back-button-snippet/
    https://progressivewebapps.com/design/app-like-ux/
72. Scroll daftar panjang stabil (scan 17 Des 2026): bag/roster besar
    tidak lompat saat item ditambah, dihapus, atau difilter; tidak ada
    celah kosong saat scroll cepat; posisi scroll dan pilihan bertahan
    sesudah kembali dari layar detail. Hanya satu otoritas anchoring
    (browser atau kode) yang mengompensasi pergeseran, bukan dua-duanya.
    Sumber: https://skillmd.com/skills/voidmatcha/large-list-data-grid-contracts
73. Antrean toast satu kolom (scan 17 Des 2026 11:51 WIB): maks ~3
    toast tampil bersamaan, duplikat digabung satu dengan hitungan,
    banner masuk antrean bukan tumpuk. Toast tidak menutupi hero
    lobby, target battle, atau tombol aksi utama. Sumber:
    https://skillmd.com/skills/felixarvid2/mobile-portrait-game-ui
74. Lisensi font + teks live (scan 17 Des 2026): semua font
    terverifikasi lisensi distribusi web/komersial dan dicatat;
    label UI berupa teks live, bukan dibakar ke gambar — pengecualian
    hanya logo dan nameplate ultimate sebagai karya tipografi.
    Sumber: https://toziagency.com/blog/mobile-game-ui-art-checklist/
75. Layar kalah anti-tap-salah (scan 17 Des 2026): layar kalah
    memblokir tombol battle di bawahnya dan menuntut tap disengaja
    sesudah jeda singkat; tap panik terakhir tidak boleh langsung
    retry, keluar, atau menghabiskan energy. Sumber:
    https://skillmd.com/skills/felixarvid2/mobile-portrait-game-ui
76. Form nama pemain (scan 17 Des 2026): tanpa autofocus sebelum
    pemain melihat pilihan, input ≥16px agar iOS tidak zoom otomatis
    dan layout tidak lompat, autocapitalize + enterkeyhint benar,
    nama terpanjang yang diizinkan diuji di semua permukaan tampil.
    Sumber: https://skillmd.com/skills/felixarvid2/mobile-portrait-game-ui
77. Satu formatter angka + ikon mata uang konsisten (scan 17 Des 2026
    12:51 WIB): semua angka resource/harga lewat satu formatter —
    singkatan K/M konsisten di ambang yang sama, pemisah ribuan sama,
    digit tabular; ikon mata uang yang sama persis di top bar, harga
    shop, hadiah quest, dan tombol summon (satu mata uang = satu ikon
    di mana pun). Harga tidak pernah terpotong/ellipsis di skala font
    terbesar; container dianggarkan untuk string terpanjang, bukan
    string contoh. Sumber:
    https://gridwright.store/blog/idle-game-ui-pixel-art
    https://teemo.dev/game-design/concepts/currency-design/systems/ux-ui-and-accessibility/
78. Drag-drop formasi aman (scan 17 Des 2026): saat hero/item diseret,
    ghost mengikuti jari dengan offset titik pegang (tidak lompat ke
    tengah), slot tujuan valid menyala dan slot invalid meredup
    sejak drag mulai, lepas di tempat invalid = item animasi kembali
    ke asal tanpa mengubah state; drag tidak bertabrakan dengan
    scroll daftar (jarak ambang/long-press jelas), dan selalu ada
    jalur tap-tap sebagai alternatif drag. Sumber:
    https://namethatui.com/web/drag-and-drop
    https://spacesheep.dev/@davidwaterston/drag-and-drop-terms
79. Countdown jujur (scan 17 Des 2026): unit waktu sesuai jarak —
    hari untuk deadline berhari-hari (tampilkan tanggal + jam lokal),
    jam untuk hitungan jam, detik hanya di bawah 1 jam; merah dan
    denyut hanya untuk kehilangan nyata yang dekat, bukan banner
    shop; reset berulang (harian/mingguan) dibedakan visual dari
    deadline sekali-tamat; timer tidak menempel harga/tombol beli.
    Sumber: https://riselayouts.site/event-banners-timing-and-urgency
80. Stack timer buff/debuff terbaca (scan 17 Des 2026): daftar efek
    berdurasi dibatasi tampil bersamaan (maks ~4 baris, sisanya
    ringkasan), tiap efek ikon + sisa durasi, peringatan visual
    sebelum habis, memperbarui efek yang sama = refill baris yang
    sama bukan baris dobel, dan timer berhenti saat pause/cutscene.
    Sumber: https://brunodelorence.com/components/effect-timer
81. Replay deterministik berversi (scan 17 Des 2026 13:51 WIB): replay
    battle = seed + daftar aksi semantik + versi format/build + checksum,
    bukan video. Putar ulang berkali-kali dan di frame rate/speed berbeda
    menghasilkan hash state akhir yang sama; checkpoint berkala mendeteksi
    divergensi dan replay berhenti bertanda tidak kompatibel, bukan
    menampilkan hasil menyesatkan. Replay versi lama sesudah balance
    berubah ditolak dengan pesan jelas. RNG battle hanya dari generator
    ber-seed milik battle — Math.random/waktu dinding di jalur battle =
    GAGAL. Sumber:
    https://gameportalscript.com/blog/html5-game-replay-system
    http://learn.sharebox.app/game-engine-in-c/3-3/
82. Ekspor gambar share (scan 17 Des 2026): kartu PNG hasil studio foto/
    summon/battle diuji ekspor sungguhan di browser HP — canvas tidak
    tainted (aset same-origin/CORS benar), toBlob tidak null (batas ukuran
    canvas perangkat), fallback unduh bila navigator.share file tidak ada,
    resolusi sesuai janji (devicePixelRatio diperhitungkan, tidak blur),
    watermark/logo tidak menutupi wajah hero, dan tidak ada data pribadi
    (uid, email) ikut terbakar ke gambar. Tombol share yang diam/gagal
    tanpa pesan = GAGAL. Sumber:
    https://www.hackingnote.com/en/how-to/how-to-download-canvas-as-an-image/
    https://dev.to/fatt/skipping-satori-wasm-client-side-canvas-2d-share-cards-on-cloudflare-pages-free-tier-4dfo
83. Odds terverifikasi tiga lapis (scan 17 Des 2026): peluang summon/drop/
    tempa ulang cocok di tiga lapis — (1) hitungan eksak dari tabel +
    aturan pity/garansi, (2) simulasi headless jutaan draw lewat logika
    yang benar-benar dikirim (chi-square/binomial per rarity), (3) hasil
    tercatat pemain dengan interval kepercayaan. Teks ke pemain mengikuti
    aturan Zulfan (tanpa teks persen di summon); yang diaudit angka
    internalnya, dan aturan pity/garansi tertulis jelas sebelum pemain
    mengeluarkan diamond. Satu lapis saja yang dicek = BELUM-LOLOS.
    Sumber: https://ai.szolotov.com/plugins/gamedev/loot-odds-verification/
    https://heroiclabs.com/blog/pity-systems-gacha-and-loot-boxes-what-studios-owe-players/
84. Seed harian adil (scan 17 Des 2026): tantangan seed tanggal
    menghasilkan musuh/mutator identik di semua perangkat dan browser
    (aritmetika integer 32-bit, bukan float yang beda antar-engine),
    aliran RNG bercabang per keperluan supaya satu draw tambahan tidak
    menggeser semuanya, rollover mengikuti jam reset resmi game bukan
    tengah malam lokal diam-diam, dan memajukan jam HP tidak membuka
    hadiah besok lebih awal tanpa ketahuan. Diuji: dua browser berbeda
    seed sama = tantangan sama persis. Sumber:
    https://www.jonathas.net/determinism-in-games.html
    https://dev.to/gowtham_r_2002/one-seed-same-puzzle-for-everyone-seeded-rng-for-a-fair-daily-challenge-1h7d
85. Input buffering jujur (scan 17 Des 2026 14:51 WIB): tap yang masuk
    saat animasi battle/UI berjalan tidak boleh hilang diam-diam dan tidak
    boleh meledak basi sesudahnya. Satu niat terakhir saja yang diantre,
    kedaluwarsa 150–250ms, antrean dibersihkan saat ganti scene, modal
    terbuka, hero mati, atau battle berakhir; tap yang sama tidak pernah
    mengeksekusi dua kali. Feedback pressed tetap tampil seketika
    (gerbang 52/63) walau eksekusi menunggu. Diuji video: tap skill tepat
    sebelum animasi selesai, tap beruntun cepat, tap lalu buka modal.
    Sumber: https://bugnet.io/blog/how-to-fix-ability-input-queue-firing-a-stale-action-after-a-long-cast
    https://www.developersdigest.tech/blog/button-one-job-responsive-ui
86. Hitbox alpha figur (scan 17 Des 2026): area transparan sprite figur
    besar (hero lobby, boss, angel summon) tidak memblokir tombol/elemen
    di belakangnya — tap di ruang kosong kotak sprite jatuh ke elemen di
    bawahnya atau ruang kosong, bukan memicu figur. Pixel-perfect alpha
    hanya untuk figur interaktif besar karena mahal per tes; tombol kecil
    tetap hitbox geometri ≥48dp (gerbang 34). Diuji tap di empat sudut
    transparan kotak figur di kedua orientasi.
    Sumber: https://phaser.io/oss/docs/phaser/concepts/input
87. Long-press tooltip konsisten (scan 17 Des 2026): tahan untuk info
    (skill/item/buff) memakai delay yang sama di semua layar, tidak ikut
    memicu klik/drag/scroll saat dilepas, tooltip tidak tertutup jari dan
    tidak menutupi wajah figur/tombol aksi, hilang saat jari lepas atau
    tap di luar, dan selalu ada jalur tap info alternatif (tidak ada info
    yang hanya bisa diakses long-press). Tooltip yang muncul sesudah
    scroll dimulai atau klik ikut jalan saat lepas = GAGAL.
88. Gesture browser tidak mencuri game (scan 17 Des 2026): double-tap
    tidak zoom, pinch tidak menggeser layout, overscroll/pull-to-refresh
    tidak muncul, long-press tidak menyeleksi teks/memunculkan callout,
    dan pointercancel (rotasi, pindah app, gesture sistem) diperlakukan
    persis seperti lepas jari — drag/tombol tidak nyangkut. touch-action
    diatur per permukaan: none di canvas battle/lobby, pan-y di daftar
    scroll supaya scroll daftar tetap jalan. Diuji di browser HP asli,
    bukan hanya emulator desktop.
    Sumber: https://www.vibestackweekly.com/touch-controls-for-html5-games/
    https://frontrow.games/guides/make-your-browser-game-work-on-a-phone/
89. Salin kode tidak boleh diam gagal (scan 17 Des 2026 15:51 WIB):
    semua tombol salin (kode formasi, replay, tantangan, redeem)
    wajib umpan balik sukses/gagal yang terlihat; Clipboard API
    hanya jalan di secure context + gestur user, jadi wajib
    fallback textarea readonly + seleksi manual yang ditampilkan
    bila API ditolak/tidak ada. Tombol salin yang diam saja di
    HTTP/WebView/iframe = GAGAL. Diuji: HTTPS, HTTP lokal,
    WebView, dan sesudah await panjang. Sumber:
    https://pxbo.com/en/guides/clipboard-guide/
    https://www.frontend.beauty/learn/react/use-copy-to-clipboard
90. Simulasi ekonomi sumber-sink (scan 17 Des 2026): sebelum
    harga/reward berubah, simulasikan pemain F2P 7/30/90 hari —
    pemasukan diamond/gold/energy vs sink (summon pity, skin,
    background, tempa) — rasio sumber:sink mendekati seimbang di
    mid-game, tidak ada sumber repeatable tanpa cap yang membuat
    mata uang tidak berarti, dan diamond gratis cukup untuk pity
    dalam waktu wajar yang dinyatakan. Harga ditetapkan dari
    simulasi, bukan perasaan. Sumber:
    https://unity.com/resources/game-economy-design-guide
    https://aplusgamesstudio.com/blog/game-economy-design
91. Resolusi canvas DPR terukur (scan 17 Des 2026): buffer canvas
    = ukuran CSS x devicePixelRatio dengan cap (default maks 2,
    turun adaptif bila frame time lewat anggaran), teks HUD tetap
    tajam walau render scale turun. Canvas buram di HP DPR tinggi
    atau render DPR 3 penuh sampai patah di HP kentang = GAGAL.
    Diuji screenshot + frame time di DPR 1/2/3 dan sesudah rotasi
    (transform tidak menumpuk). Sumber:
    https://developer.playkovo.com/developers/blog/canvas-resolution-devicepixelratio-html5-games
    https://html5gamesstudio.com/guides/html5-game-scaling
92. Fokus modal + label pembaca layar (scan 17 Des 2026): modal
    memerangkap fokus di dalamnya, fokus awal ke aksi aman,
    tutup mengembalikan fokus ke tombol pembuka; tombol ikon
    canvas/DOM punya label teks yang bisa dibaca pembaca layar
    dan status (disabled/locked + alasan) terbaca tanpa melihat
    warna. Fokus lolos ke layar belakang modal = GAGAL.
93. WebGL context lost (scan 17 Des 2026 16:51 WIB): dengarkan
    `webglcontextlost` dengan `preventDefault()` wajib (tanpa itu
    context tidak bisa dipulihkan), pause loop + overlay jujur,
    bangun ulang semua resource GPU (buffer/texture/program) saat
    `webglcontextrestored`. FPS dihitung dari frame yang benar-benar
    tergambar, bukan callback rAF — canvas hitam dengan FPS naik =
    GAGAL. Diuji paksa `WEBGL_lose_context.loseContext()` di tengah
    battle dan lobby, lalu restore. Sumber:
    http://dev.to/scottbuilds/your-canvas-went-black-but-your-fps-counter-went-up-29g6
94. Kecepatan sama di 60/120Hz (scan 17 Des 2026): semua gerak,
    partikel, dan animasi berbasis delta waktu ter-clamp atau fixed
    timestep — tidak ada gerak "per frame" yang jadi dua kali lebih
    cepat di layar 120Hz, dan delta raksasa sesudah tab/app
    background tidak melempar animasi/fisika. Diuji: jumlah update
    simulasi per detik sama di 60 vs 120 callback, dan refocus
    sesudah 10 detik background tanpa lompatan. Sumber:
    https://dev.to/instant_games/fixed-timestep-game-loops-in-javascript-same-speed-on-60hz-and-120hz-screens-56im
95. Klaim idempoten (scan 17 Des 2026): tiap hadiah quest/event,
    pembelian shop, dan klaim pass punya ID klaim unik yang dicatat
    bersama pemberianya; tap dobel, retry sesudah timeout, tutup-
    buka app di tengah klaim, dan dua tab bersamaan menghasilkan
    tepat satu pemberian plus struk hasil pertama — bukan dua,
    bukan nol. Menonaktifkan tombol sesudah tap saja tidak cukup
    sebagai bukti. Sumber:
    https://www.darkcore.net/why-game-rewards-arrive-twice/
    https://bugnet.io/blog/how-to-prevent-duplicate-reward-grants-from-retries
96. Multi-touch per pointerId (scan 17 Des 2026): kontak dilacak per
    `pointerId`, bukan satu posisi global — dua jempol bersamaan
    (tahan tombol + tap skill, drag formasi + tap batal) tidak
    saling mencuri atau menggabungkan input; `pointercancel`
    membersihkan kontak terkait ke keadaan netral; event mouse
    sintetis sesudah sentuh tidak mengeksekusi aksi kedua. Diuji
    tap dua tombol bersamaan + jari ketiga + cancel di tengah drag.
    Sumber: https://simplified.media/guides/mobile-touch-controls
97. Audio unlock jujur (scan 17 Des 2026): AudioContext dibuat atau
    di-`resume()` di dalam gestur pemain pertama (tap-to-start),
    `state === "running"` dicek sebelum suara dijadwalkan, dan
    sesudah pindah app/telepon/kunci layar audio pulih tanpa bisu
    permanen. Suara yang dijadwalkan ke context suspended lalu
    hilang diam-diam, atau BGM yang tidak pernah mulai di kunjungan
    pertama, = GAGAL. Sumber:
    https://xndr.io/blog/web-audio-unlock-game-audio
98. Fringe alpha figur (scan 17 Des 2026 17:51 WIB): halo gelap/terang
    di tepi figur = ketidakcocokan straight vs premultiplied alpha atau
    warna matte lama di piksel semi-transparan. Aset figur wajib alpha
    bleed (RGB tepi didilasi 1–2px ke area alpha 0) dan satu konvensi
    alpha dinyatakan di pipeline; diuji figur di atas hitam pekat DAN
    putih pekat zoom 200% — rim yang berubah mengikuti background =
    GAGAL, bukan outline gambar. Sumber:
    https://dev.to/member_ecae9f8e/fixing-green-fringes-dark-halos-on-transparent-2d-sprite-sheets-chroma-key-despill-alpha-bleed-4idh
    https://loopixel.com/blog/sprite-white-edges-halo-fix
99. Seam loop idle (scan 17 Des 2026): frame pertama dan terakhir loop
    idle cocok pose DAN arah gerak (rambut/cape tidak berbalik arah di
    titik sambung), kaki napak tidak ikut bob badan, kedip di jam
    berbeda dari siklus napas supaya loop tidak terkunci mekanis.
    Dibuktikan video minimal 3 putaran loop; pop/lompat di seam atau
    ekspresi merayap berubah = GAGAL. Sumber:
    https://www.magicboat.net/mobile/en/blog/ai-anime-loop-seam-fix
    https://dopesheet.dev/techniques/cm-idle-loop
100. Kontras teks di atas background bergerak (scan 17 Des 2026):
    teks di atas lobby/battle beranimasi diukur kontrasnya di frame
    terterang/terburuk tepat di belakang glyph, bukan rata-rata layar
    dan bukan satu frame bagus. Perbaikan = scrim gradien lokal
    ber-easing di zona teks (bukan veil hitam rata yang mematikan
    gambar), diuji di semua crop rasio. Melengkapi gerbang 35.
    Sumber:
    https://designmultimedia.com/dynamic-contrast-in-motion-how-to-ensure-text-legibility-over-video-and-translucent-surfaces/
    https://renderlint.yitec.net/blog/color-contrast-gradients-images/
101. Overdraw aditif ultimate bertumpuk (scan 17 Des 2026): efek
    aditif (api jiwa, spark, flash) yang menumpuk sampai putih jenuh
    menelan figur, target, dan bar HP/MP = GAGAL walau tiap efek
    sendirian bagus. Anggaran partikel + luas area aditif per
    ultimate/rantai ultimate; momen tersibuk di video tetap terbaca
    siapa menyerang siapa. Melengkapi gerbang 13/41/44.
102. Rotasi/resize tengah momen canggung (scan 17 Des 2026): ganti
    orientasi/ukuran jendela di tengah battle, modal berlapis, dan
    scroll daftar panjang tidak mereset state battle, posisi scroll,
    pilihan, atau menggandakan transform canvas (DPR/scale tidak
    menumpuk sesudah rotasi berulang). Diuji rotasi bolak-balik 3x di
    tengah battle dan modal, bukan hanya di lobby. Melengkapi
    gerbang 33/45/91.
103. Pemanasan shader cold start (scan 17 Des 2026 18:51 WIB): shader
    WebGL/WebGPU dikompilasi saat pertama kali dipakai — ultimate/summon/
    efek pertama di kunjungan pertama tidak boleh hitch/freeze. Semua
    program efek utama di-warm-up di belakang loading screen (render
    off-screen varian yang benar-benar dipakai, termasuk varian render
    target postFX), jumlah varian shader dijaga kecil. Diuji tiga lari:
    cold (cache shader bersih), warm (ulang langsung), restart — spike
    frame time hanya boleh di loading, bukan di gameplay. Lari uji dari
    profil yang sudah panas saja = BELUM-LOLOS. Sumber:
    https://docs.wavedash.com/tutorials/shader-stutter
    https://knowledgearcana.com/mechanics/shader-compilation-stutter-explained/
104. Penetrasi figur (scan 17 Des 2026): rambut, kain/cape, senjata,
    tangan, dan aksesori tidak menembus tubuh sendiri, meja/kursi lobby,
    lantai, atau figur lain di frame mana pun — dicek di frame ekstrem
    gerak idle/skill/ultimate (video, bukan pose diam) dan di close-up
    ultimate. Tangan tenggelam di kain/rambut, cape memotong kaki, senjata
    lewat menembus torso = GAGAL walau screenshot diam bersih. Sumber:
    https://bugnet.io/blog/how-to-fix-cloth-clipping-through-the-character-body
    https://www.quickmagic.ai/Learning/getting-started/How-Anti-Penetration-Correction-Makes-Cleaner-Animations
105. Ujung bar HP/MP jujur (scan 17 Des 2026): bar kosong hanya bila
    nilai 0, bar penuh hanya bila nilai penuh. HP tersisa 1 tidak boleh
    tampil bar kosong atau angka 0; HP belum penuh tidak boleh tampil bar
    penuh. Pembulatan segmen/angka dipaksa benar di kedua ujung (round
    biasa di tengah, clamp 1..segmen-1 selama 0<nilai<penuh), nilai
    negatif/kelebihan heal di-clamp sebelum digambar, max 0 tidak
    membagi nol. Bar yang berbohong di ujung = GAGAL. Sumber:
    https://spielerando.com/en/wiki/rpg-health-bar-looks-wrong
106. Affordance scroll (scan 17 Des 2026): daftar/panel yang bisa
    di-scroll wajib kelihatan bisa di-scroll sebelum disentuh — item
    separuh terlihat terpotong di tepi dan/atau fade/shadow tepi yang
    hanya tampil selama masih ada isi tersembunyi di arah itu dan hilang
    saat sampai ujung. Daftar yang terlihat sudah habis padahal masih
    ada isi di bawah (item terakhir pas rata tepi), fade yang tetap
    tampil di ujung daftar, dan dua sumbu scroll sekaligus dalam satu
    panel = GAGAL. Melengkapi aturan scroll-bukan-slide Zulfan. Sumber:
    https://morgancarter.com.au/design-solutions/affordance-for-overflowing-content
    https://skillmd.com/skills/dembrandt/scroll-areas
107. Lapisan hantu transparan (scan 17 Des 2026 19:51 WIB): overlay
    opacity 0, backdrop sisa animasi tutup, dan panel yang sudah
    "ditutup" tidak boleh tetap memblokir tap di bawahnya — yang
    terlihat di depan wajib yang menerima sentuhan (pointer
    ownership = paint order), modal memblokir input di bawahnya
    bahkan di area yang tidak tertutup panelnya. Diuji sesudah
    modal/toast/ultimate/summon selesai: elementFromPoint di tengah
    tombol utama harus tombol itu sendiri, dan tap pertama sesudah
    tutup langsung bekerja, bukan tap "membangunkan" layar.
    Melengkapi gerbang 43. Sumber:
    https://skillmd.com/skills/alientechsoftware/nc-uiux-z-order
108. Gambar gagal muat di tengah sesi (scan 17 Des 2026 19:51 WIB):
    figur/background/ikon yang gagal atau lambat dimuat tampil
    sebagai placeholder blend seukuran dan serasio sama persis,
    dengan retry — bukan ikon broken browser, alt text bocor, kotak
    kosong, figur hilang diam-diam, atau layout yang lompat saat
    gambar akhirnya datang. Diuji dengan memutus jaringan di tengah
    lobby/battle/summon, bukan hanya loading awal. Melengkapi
    gerbang 48/57. Sumber:
    https://wyatt-fleming.com/prompts/467-visual-screenshot-audit-mobile-mcp
109. Reduced motion (scan 17 Des 2026 19:51 WIB): setting kurangi
    gerak (sistem atau in-game) mematikan screen shake, flash besar,
    parallax berat, dan animasi berulang yang mengganggu, tapi
    informasi tetap utuh tanpa gerak — siapa menyerang siapa, damage,
    giliran, dan penanda rarity tetap terbaca dari bentuk/label/
    angka, dan tidak ada akses/fitur yang hilang karena animasi
    dimatikan. Animasi yang jadi satu-satunya pembawa informasi =
    GAGAL. Sumber:
    https://qapractices.com/checklists/mobile-usability-testing-checklist/
    https://www.floow.design/blog/mobile-app-accessibility
110. Status bar per layar (scan 17 Des 2026 19:51 WIB): ikon jam/
    baterai/sinyal sistem kontras terhadap background tiap layar
    (konten status bar terang di layar gelap, gelap di layar terang),
    tidak double-drawn, tidak hilang tanpa sengaja, dan tidak ditimpa
    konten/tombol game. Diuji di layar paling terang dan paling gelap
    (lobby siang, ultimate, summon), bukan satu layar tengah.
    Melengkapi gerbang 33. Sumber:
    https://wyatt-fleming.com/prompts/467-visual-screenshot-audit-mobile-mcp
111. Leaderboard tanpa bot (perintah Zulfan 17 Des 2026 20:24 WIB:
    "leaderboard2 arena tuh kosongin aja, kan blom ada pemainnya, bot
    gaush dikasih rank di leaderboard"): leaderboard arena lokal per
    negara + dunia hanya berisi pemain asli (sebelum server live:
    pemain sendiri saja, negara lain kosong dengan penjelasan).
    Bot/simulasi hanya lawan War, tidak pernah tampil sebagai baris
    leaderboard, tidak punya nomor rank, dan tidak disebut pemain.
    Satu baris bot ber-rank di leaderboard mana pun = GAGAL.
112. Format angka besar jujur (scan 17 Des 2026 20:51 WIB): gold/
    diamond/damage/CP besar tampil ringkas konsisten (K/M/B, satu
    desimal) di HUD, tapi nilai persis selalu bisa dilihat di
    detail/tooltip; pembulatan tidak berbohong di ujung (999.999
    tidak tampil 1.0M sebelum benar sejuta, harga tidak tampil
    lebih murah dari harga sebenarnya, saldo cukup/tidak cukup
    dihitung dari nilai persis bukan tampilan ringkas). Angka
    ringkas yang mengubah keputusan beli = GAGAL. Sumber:
    https://www.simpleidle.com/learn/big-number-notation-explained
    https://deepwiki.com/indomit/progress_knight_2/11.3-display-formatting
113. Penanda status target (scan 17 Des 2026 20:51 WIB): status
    yang mengubah pemilihan target/stack (provoke, stealth,
    escort/kawal, chain/jejak, counter siap) terbaca dari bentuk
    ikon + label/angka stack, bukan warna saja; angka stack tidak
    tertutup figur/bar dan berubah seketika saat stack berubah;
    prioritas status yang bertabrakan tertulis di tooltip. Status
    aktif yang tidak terlihat sebelum pemain commit serangan =
    GAGAL. Sumber: https://epic7tools.dev/effects/
    https://browndust2meta.com/mechanics/glossary/
114. Antrean serangan di luar giliran (scan 17 Des 2026 20:51 WIB):
    counter/follow-up/extra attack punya cap anti-loop terbukti
    (counter tidak memicu counter, maks per hero per ronde), antrean
    trigger terlihat urutannya di log, dan skip/speed menghasilkan
    hasil akhir + log yang sama persis dengan menonton penuh.
    Loop trigger tak berujung, hasil beda karena skip, atau input
    terkunci tanpa jalan skip = GAGAL. Sumber:
    https://www.epic7helper.com/effects
    https://www.epic7helper.com/hero/charles
115. Medan slot terbaca sebelum commit (scan 17 Des 2026 20:51 WIB):
    sifat medan/terrain slot formasi terlihat dan terbaca (ikon+
    label+efek) di layar formasi sebelum battle dimulai, tampil
    sama persis di battle, menyatu di lantai arena bukan kotak/
    lingkaran tempelan, dan tidak menutupi kaki/grounding figur.
    Efek medan yang baru diketahui sesudah battle jalan, atau
    penanda medan beda antara formasi dan battle = GAGAL. Sumber:
    https://www.bluestacks.com/blog/game-guides/arknights/ak-combat-guide-en.html
    https://arknights.fandom.com/wiki/Buff
116. Peluang segel sebelum commit (scan 17 Des 2026 21:51 WIB):
    peluang akhir debuff/control terhadap target terpilih tampil
    sebelum pemain commit (angka, bukan warna saja), resistance
    boss terbaca di pratinjau stage dan panel musuh, dan feedback
    gagal membedakan "Ditolak" (resist roll) dari "Kebal"
    (immune) di teks melayang + log battle. Cap peluang (mis.
    85%) tertulis di tooltip skill; tidak ada resist tersembunyi
    yang tidak dijelaskan di mana pun. Debuff gagal tanpa sebab
    terbaca = GAGAL. Sumber:
    https://epic7tools.dev/guides/combat/
    https://hideoutguides.com/games/epic-seven/beginner-guide
117. Tray status overflow (scan 17 Des 2026 21:51 WIB): ikon
    buff/debuff per unit punya cap tampil; kelebihan diringkas
    "+n" yang bisa ditap membuka daftar lengkap (nama, stack,
    sisa durasi, bisa/tidak bisa disapu) tanpa menutupi wajah
    figur, bar HP, atau tombol skill. Cap debuff per unit dan
    aturan tertua-tertimpa tercatat di log saat terjadi. Ikon
    status meluber keluar tray/menimpa UI lain = GAGAL. Sumber:
    https://gamedesignerx.com/blog/burning-chilled-stunned-designing-status-effects-that-stack-without-breaking-your-game
    https://origin.ludo.guide/guide/epic-seven/getting-started/basic-combat-mechanics/buffs-debuffs-explained
118. State mati/bangkit terbaca (scan 17 Des 2026 21:51 WIB):
    figur hero mati tetap terlihat di slotnya (rebah/redup,
    grounding tetap, tidak hilang/terpotong), tidak bisa dipilih
    target skill biasa, dan hanya ter-highlight sebagai target
    sah saat skill Bangkit dipilih; ikon Tekad/guts dan Segel
    Arwah anti-revive terlihat sebelum pukulan mematikan, bukan
    sesudah. Hero mati yang hilang dari layar atau revive yang
    mengenai target salah tanpa penjelasan = GAGAL. Sumber:
    https://epic7tools.dev/heroes/ruele-of-light/
    https://www.epic7helper.com/hero/ruele-of-light
119. Bar patah boss tertelegraf (scan 17 Des 2026 21:51 WIB):
    jumlah bar patah tersisa dan efek patah berikutnya (ikon +
    teks singkat) tampil sejak awal battle di dekat bar HP boss,
    sama persis dengan yang benar-benar terjadi saat bar patah;
    aturan damage berlebih (pindah/dibuang) dan apakah DoT bisa
    mematahkan tertulis di info stage/panel boss. Efek patah
    kejutan yang tidak pernah ditampilkan sebelum terjadi =
    GAGAL. Sumber:
    https://gamewith.net/fate-grand-order/75823
    https://mmoculture.com/tips-guides/fate-grand-order-challenge-quest-guide/
120. ULT READY tanpa bar, status di atas HP (perintah Zulfan 17 Des
    2026 22:01 WIB): tidak ada bar/plate/tombol ULT READY di battle;
    tulisan "ULT READY" polos (tetap bisa diketuk untuk ult
    interrupt) duduk tepat di atas bar HP hero, dan ikon
    buff/debuff (+ ringkasan "+n") juga di baris yang sama di atas
    bar HP unitnya — bukan di bawah figur/kaki. Nama unit digeser
    naik supaya tidak tertimpa baris itu. Boss yang bar HP-nya di
    atas layar: ikon status menempel di bawah bar HP atas itu.
    Plate ULT READY atau ikon status di bawah figur = GAGAL.
121. Bar HP rapat di kepala (perintah Zulfan 17 Des 2026 22:06 WIB:
    "bar hp naik jauh dri kepala hero"): tumpukan nama + ULT READY/
    ikon buff-debuff + bar HP wajib rapat di atas kepala asli figur
    (puncak rig/alpha terukur, bukan fraksi dispH tetap) — bar HP
    ±11px di atas puncak figur, baris status 18px di atas bar, nama
    34px di atas bar. Celah kepala-ke-bar puluhan px / label melayang
    jauh dari figur = GAGAL. QC wajib mengukur jarak kepala ke bar HP
    di screenshot battle boss + normal.
122. Info stage/boss putih + penjelasan status (perintah Zulfan 17 Des 2026
    22:11–22:12 WIB): layar battle tanpa teks putih info Stage/Medan/boss
    panjang (judul Stage kiri atas dan log info awal dihilangkan; telegraf
    Bar Patah ringkas tetap). Ikon buff/debuff di atas bar HP wajib bisa
    diketuk dan memunculkan penjelasan berangka + sisa giliran
    (mis. ATK+ · ATK +30% · 2 giliran, Regen+ · +32 HP/giliran,
    Perisai HP+ · +45 HP, SPD- · SPD -30%); ikon +n juga berpenjelasan.
    Penjelasan generik tanpa angka = GAGAL.
123. Tanpa teks status di bawah kaki (perintah Zulfan 17 Des 2026
    22:16 WIB: "Ilangin aj yg dibawah kaki"): battle tidak menampilkan
    teks status/shield/aura di bawah kaki figur sama sekali. Status
    hanya ikon buff/debuff di atas bar HP + penjelasan klik berangka
    dan sisa giliran (termasuk Perisai HP+, Aura, Retak Mahkota).
    Teks ATK↑/REGEN/angka shield/Aura/RETAK menetap di bawah kaki =
    GAGAL. Float text sesaat saat peristiwa terjadi bukan teks menetap.
124. Skill Points bukan di battle (perintah Zulfan 17 Des 2026 22:23 WIB:
    "Skill points tu apa?" → "Gaush di taruh situ"): layar battle tidak
    menampilkan label/bintang/angka Skill Points menetap di mana pun.
    Mekaniknya (mulai 3/5, skill pertama biaya 1, serangan biasa +1)
    dijelaskan di tab SKILL HeroDetail; di battle skill pertama tampil
    nonaktif saat SP habis dan diketuk memunculkan toast penjelas
    dwibahasa, auto-battle tidak memilih skill pertama saat SP 0.
    Label "Skill Points ★★★ 3/5" di battle = GAGAL.
125. Crown Call/Burst bukan bar polos (perintah Zulfan 17 Des 2026
    22:24 WIB): Crown Call = plakat banner berujung runcing dark
    fantasy + ikon segel mahkota generate tool + lengkung ornamen;
    Crown Burst = meter lengkung mahkota berpermata + duri ujung +
    ikon segel di label, keadaan penuh plakat yang sama. Bar lurus
    polos/plate generik untuk keduanya = GAGAL. Tanpa bulet kuning/
    kotak dekoratif tetap berlaku (gerbang 10).
126. Sweep elemen battle semua mode (perintah Zulfan 17 Des 2026
    22:25 WIB): tiap perubahan HUD battle wajib screenshot + audit
    teks semua mode (normal, boss, arena, training, spire, hunt,
    labyrinth, guild war, raid, crownStage lain). Tulisan/bar tidak
    penting dibersihkan: strip hitam atas + Energy battle, judul
    Stage, label TURN + elemen rail, log "X — Your turn", Weak ?/?
    belum diketahui, HP/intent boneka latihan. Label penting tidak
    boleh tertimpa tombol (Crown Burst vs Item/Auto) dan tag elemen
    tidak kepotong tepi layar di mode mana pun.

127. Grounding lantai battle (17 Des 2026 22:34–22:37 WIB): kaki semua
    hero/musuh/boss di semua mode battle napak di garis lantai background
    (garis ubin/perspektif diselaraskan ke garis kaki barisan), bayangan
    kontak tegas di kaki, figur tidak ngambang. Hero arena kanan wajib
    figur transparan utuh, bukan blok potret tempelan. Label Crown Burst
    terbaca jelas; meter segel musuh lurus panjang selebar bar HP tepat
    di bawah bar HP musuh (boss: di bawah bar HP atas layar), bukan
    lengkung kecil di atas kepala.
128. Background battle lantai datar (perintah Zulfan 17 Des 2026
    22:47 WIB: "ganti aj backgroundnya klo ttep ngambang gtu"):
    semua mode battle wajib background lantai datar perspektif jelas
    (horizon rendah, lantai ubin datar memenuhi bawah layar, garis
    ubin selaras garis kaki barisan belakang/depan). Background
    interior berdinding/tirai/singgasana yang membuat hero barisan
    belakang berdiri di depan dinding = GAGAL. Variasi mode/chapter
    lewat tint, bukan ganti geometri lantai. Ornamen lengkung
    ungu-kuning kecil melengkung di plakat Crown Call dilarang
    (Zulfan 22:48-22:51 WIB): Crown Call = bar daya LURUS jelas di
    plakatnya, terisi +34/ronde, persen terbaca, full sedikit
    bercahaya berdenyut supaya pemain ngeh lalu klik barnya; klik
    sebelum full menjelaskan persen daya, bukan diam/gagal senyap.
129. Relik terkunci class terbaca (scan 17 Des 2026 22:51 WIB):
    kartu relik/artefak menampilkan class yang boleh memakai
    (ikon + label) sebelum pemain enhance/pasang; relik salah
    class tidak bisa dipasang dan alasannya tertulis, bukan
    diam-diam tidak berefek. Aturan tidak-menumpuk relik sama
    dalam satu tim tertulis di kartu. Sumber:
    https://epicsseven.wiki/guides/epic-seven-artifact-guide
130. Elemen + miss/crit sebelum commit (scan 17 Des 2026):
    keunggulan/kekalahan elemen terhadap target terpilih
    terbaca dari ikon bentuk + label (bukan warna saja) di
    formasi dan saat memilih target; miss menampilkan teks
    "Meleset" dan tetap damage berkurang (tidak hilang total),
    ultimate tidak pernah miss. Crit chance/damage + cap-nya
    tampil di sheet hero. Sumber:
    https://epic7tools.dev/guides/combat/
131. Bonus set + stat terbuang (scan 17 Des 2026): layar hero/
    equip menampilkan set aktif, jumlah potong terpasang, dan
    bonus potong berikutnya yang belum tercapai; stat di atas
    cap ditandai terbuang dengan angkanya sebelum equip
    dipasang. Set yang terlihat aktif padahal potong kurang =
    GAGAL. Sumber: https://epic7tools.dev/equipment/
132. Pratinjau urutan giliran jujur (scan 17 Des 2026): urutan
    giliran pembuka yang ditampilkan di formasi/pratinjau stage
    sama persis dengan urutan battle asli (tanpa varians acak
    awal tersembunyi); dorong/tarik rel giliran terlihat
    menggeser ikon di rel seketika. Pratinjau yang meleset dari
    kejadian = GAGAL, sekelas gerbang 47. Sumber:
    https://epic7tools.dev/guides/speed/
133. Tidak ada teks numpuk/ketutupan + Crown Burst lurus + ikon relik
    (perintah Zulfan 17 Des 2026 23:04–23:18 WIB, mengoreksi gerbang
    125): sweep SEMUA layar full game, detektor bounds teks + screenshot
    asli dilihat satu-satu; satu teks tumpang tindih/ketutupan ikon/
    kepotong = GAGAL. Crown Burst = bar daya LURUS jelas (bukan
    lengkung), label + persen terbaca, klik saat penuh jalan. Tulisan
    Shield/Weak/nama musuh tidak ketutupan ikon niat. Relik wajib ikon
    gambar asli per relik tampil di panel Build DAN formasi, bukan cuma
    tulisan. Kartu hero gaya Seven Knights/Epic Seven: potret besar,
    rarity kiri atas, Lv kanan atas, nama jelas kiri bawah, bintang di
    bawah nama, class/elemen kanan bawah. Formasi battle rapat diamond
    ala Epic Seven (belakang boleh sebagian ketutup depan, tetap
    terbaca), figur idle berdiri menghadap musuh, gaya hanya saat
    menyerang. Gerak hero pakai beberapa tool gratis (Rigby2D tulang +
    GSAP timeline badan; riset DragonBones/Bone-2D dicatat), laporkan
    tool yang benar-benar kepakai. Skill bug/QC dipakai beneran
    (bug-slop falsifikasi kandidat, ui-ux-pro-max), bukan cuma dibaca.
134. Lobby utuh berkaki + arena bukan kartu + QC tool stack (perintah
    Zulfan 17 Des 2026 23:35–23:36 WIB): hero lobby wajib figur
    transparan utuh blend, kepala-kaki terlihat, kaki napak di atas
    dock, hadap pemain/tengah lobby; bust/aura heroes-cut landscape
    yang kakinya tidak ada atau tenggelam di tepi bawah = GAGAL,
    walau asetnya transparan. Hero arena kanan dan turn-fig wajib
    figur battle transparan; fallback portrait opaque/persegi yang
    tampil sebagai kartu tempelan = GAGAL, termasuk saat tekstur
    masih di antrean Boot deferred — tekstur kritis scene wajib
    ikut preload scene itu. QC wajib stack handal yang benar-benar
    jalan: Playwright screenshot/console/request + detektor bounds
    + assert tekstur/bounds figur + qc_gate.py (OpenCV/SSIM/pixel
    diff, selftest dulu) + bug-slop falsifikasi + mata screenshot
    satu-satu; riset repo GitHub QC (Playwright/pixelmatch/odiff/
    Backstop/VRT) dicatat lisensi + dipakai/ditolak beralasan.
135. Pemilih kontrak risiko jujur (scan 17 Des 2026 23:51 WIB):
    layar kontrak tantangan menampilkan total risiko = jumlah
    level kontrak terpilih, kontrak sekeluarga yang saling
    eksklusif tidak bisa dobel, kontrak bantuan yang
    meng-nol-kan risiko tertulis jelas, dan cap hadiah risiko
    terlihat sebelum mulai. Total yang tidak sama dengan
    jumlah kontrak = GAGAL. Sumber:
    https://arknights.fandom.com/wiki/Contingency_Contract
136. Hero trial berlabel (scan 17 Des 2026 23:51 WIB): hero
    pinjaman trial banner berlabel TRIAL di formasi/battle,
    tidak masuk koleksi/bond/quest hero, hadiah trial hanya
    sekali dan tertulis; sesudah trial selesai hero tidak
    tertinggal di roster. Sumber:
    https://game8.co/games/Honkai-Star-Rail/archives/408765
137. Planner material hitung benar (scan 17 Des 2026 23:51 WIB):
    planner menampilkan butuh/punya/kurang per material
    termasuk bahan craft tingkat bawah, kekurangan menaut ke
    blok stage sumbernya, angka kurang tidak negatif dan
    berubah seketika saat inventaris berubah. Sumber:
    https://arknightsrecruitmentcalculator.org/material/
138. Sinergi faksi terlihat sebelum battle (scan 17 Des 2026
    23:51 WIB): bonus faksi aktif + tier berikutnya tampil di
    formasi, hanya menghitung hero terpasang (bukan cadangan),
    persen sama persis dengan yang diterapkan di battle.
    Sumber: https://www.rappy-world.com/guide/afk_journey_beginner_guide_tips_for_your_first_week
139. Kunci + auto-salvage aman (scan 17 Des 2026 23:51 WIB):
    equip terkunci/favorit tidak pernah masuk daftar
    jual/ekstrak massal, pratinjau daftar + hasil sebelum
    eksekusi, filter auto-salvage terlihat dan bisa diubah
    sebelum repeat/background battle jalan. Satu item terkunci
    ikut terbuang = GAGAL. Sumber:
    https://epic-seven.wiki/guides/gear/
140. Jukebox terbaca (scan 17 Des 2026 23:51 WIB): daftar trek
    menampilkan terkunci/terbuka + cara membuka, trek yang
    sedang diputar ditandai, ganti trek lobby tidak memutus
    volume/mute pengaturan. Sumber:
    https://bluearchive.fandom.com/wiki/Soundtrack
141. Talent tree bercabang ala Ashes of Creation (perintah Zulfan
    18 Des 2026 00:11 WIB, referensi screenshot skill tree):
    bar ATK/DEF/HEAL, satu layar per talent berisi semua
    sub-cabangnya sekaligus sebagai kolom jalur dari akar
    mahkota di atas tengah; node ikon kecil, garis penghubung
    siku dengan panah, daun samping bergantian dari tulang
    punggung cabang, milestone lebih besar, chip tier/biaya
    kecil, nama/bonus di panel detail saat diketuk. Rantai
    zigzag satu cabang berlabel panjang ("kereta-keretaan"),
    daftar baris, atau chip cabang yang menyembunyikan cabang
    lain = GAGAL. QC: screenshot ATK/DEF/HEAL atas + scroll
    bawah + portrait, hitung node tampil per grup (80/40/40),
    detektor teks numpuk 0 di layar talent.
142. Bar class kiri kartu + kartu full tinggi (perintah Zulfan
    18 Des 2026 00:13 WIB): filter class Roster mode biasa
    berupa rel vertikal di kiri kartu hero (bukan chip banyak
    baris di atas kartu), area kartu hero mengisi atas sampai
    bawah di samping rel, kartu lebih tinggi. Chip class
    bertumpuk di atas grid sampai kartu terjepit = GAGAL.
143. Counter archetype poin tim (scan 18 Des 2026 00:51 WIB): poin
    archetype (mis. Fase Buru) tampil satu counter jelas dengan cap,
    ambang fase, dan sisa giliran fase; poin tidak overflow diam-diam,
    fase berubah terlihat di figur/skill, counter tidak menutupi wajah
    figur/bar HP. Sumber:
    https://maxcrit.com/news/reverse-1999-version-4-0-december-17-huntsworn-lilya-drake-40-free-summons
144. Preview stat pilihan sebelum klaim (scan 18 Des 2026): equip/
    hadiah stat-pilihan menampilkan hasil akhir persis sebelum klaim
    irreversible, pilihan bisa diubah sebelum konfirmasi, konfirmasi
    menamai stat yang dipilih. Klaim tanpa preview = GAGAL. Sumber:
    https://oxogames.gg/en/articles/epic-seven-8-8-aether-psyche/
145. Mileage tidak hangus jujur (scan 18 Des 2026): saldo segel/mileage
    sama di semua bar featured, label "tidak hangus" hanya bila benar
    lintas banner, tukar menampilkan hero + sisa segel sesudah tukar
    sebelum konfirmasi. Sumber:
    https://huntervault.app/blog/nikke-pity-system-gold-mileage/
146. Mode event anti-dobel (scan 18 Des 2026): hadiah sekali mode
    Cerita dan token mode Operasi tidak bisa diklaim dobel lewat ganti
    mode/rotasi/relogin; mode selesai ditandai jelas di pemilih mode.
    Sumber: https://azurlane.yo-star.com/news/
147. Batas event saat app terbuka (scan 18 Des 2026): diuji sesaat
    sebelum, tepat, dan sesudah start/expiry event/banner dengan app
    tetap terbuka melewati batas — entry, scoring, klaim, dan counter
    pity mengikuti aturan tertulis termasuk masa tenggang klaim;
    label countdown cocok zona waktu yang dinyatakan, jam HP diubah
    tidak membuka event diam-diam. Sumber:
    https://testers-hub.com/multiplayer-liveops-game-testing/
148. Papan grid event jujur (scan 18 Des 2026 01:51 WIB): isi papan
    harta/grid event ditampilkan daftarnya sebelum token pertama
    dipakai, hadiah utama pilihan pemain terkunci dan terlihat,
    petak terbuka tidak pernah kembali ke pool, jaminan petak
    terakhir benar-benar memberi hadiah utama, reset hanya sesudah
    hadiah utama didapat, sisa token akhir event dikonversi otomatis
    dengan pemberitahuan — bukan hangus diam-diam. Token grid hanya
    dari main, tidak dijual diamond. Sumber:
    https://bluearchive.gg/12-8tue-patch-notes/
    https://www.aayyy.com/hero-clash/time-secret-treasure-guide-board-pity-resets/
149. Ajudan bukan milik (scan 18 Des 2026): hero ajudan/pinjaman di
    boss sulit berlabel jelas bukan milik pemain di formasi dan
    battle, stat/level/equip tetap tampil sebelum masuk, tidak
    menerima EXP/bond/drop khusus hero, tidak bisa dibawa ke mode
    yang tidak mengizinkan, dan hasil battle tidak mengklaim hero
    itu sebagai koleksi. Sumber:
    https://maxcrit.com/news/blue-archive-kokoro-kotone-odyssey-dive-into-ocean-600-pyroxene
150. Bracket voting anti-dobel (scan 18 Des 2026): tiket suara voting
    hero hanya dari aktivitas yang dinyatakan, satu tiket satu suara,
    ganti babak/rotasi/relogin tidak menggandakan atau menghapus
    suara, jumlah suara dan aturan seri tampil terbuka, hadiah
    pemenang sesuai yang dijanjikan sebelum voting mulai; suara
    simulasi NPC dinyatakan simulasi, bukan pemain asli. Sumber:
    https://medium.com/@chloequinn.games/brown-dust-2-3-5-update-download-and-whats-new-explained-90e4b9f8dd61
151. Utas pesan hero persisten (scan 18 Des 2026): pesan hero yang
    sudah dibaca/dibalas tetap di arsip sesudah relogin dan update,
    badge pesan baru hanya bila benar ada pesan belum dibaca
    (gerbang 39), balasan pilihan tercatat dan pesan lanjutan cocok
    dengan pilihan itu, pesan terjadwal tidak terkirim dobel sesudah
    ganti zona waktu/jam HP. Sumber:
    https://noisypixel.net/browndust2-operation-christmas-3-5-year-anniversary-update/
152. Make-up + klaim retroaktif idempoten (scan 18 Des 2026):
    achievement/quest yang syaratnya terpenuhi di save lama bisa
    diklaim retroaktif sesudah perbaikan tanpa main ulang dan tanpa
    dobel (melengkapi gerbang 95); make-up login/quest/pass sesudah
    gangguan hanya untuk hari yang benar terlewat, perpanjangan pass
    sama dengan lama gangguan, hadiah kedaluwarsa saat gangguan
    dapat deadline klaim baru yang tampil di game. Diuji dengan save
    lama yang syaratnya sudah terpenuhi sebelum fitur klaim ada.
    Sumber:
    https://brutalcombo.com/news/limbus-company-fixes-stuck-line-6-encounter-and-restores-missing-schemacraft-ach
    https://track.serika.moe/news/cygames-moves-umamusume-granblue-fantasy-and-three-more-games-to-aws
153. Medan permanen dua sisi jujur (scan 18 Des 2026 02:51 WIB): efek
    medan/kabut yang kena kawan dan lawan ditandai di semua figur
    terdampak, ikon + sisa giliran + nilai efek terbaca di HP,
    label "tidak bisa dibersihkan" hanya bila benar, dan battle log
    mencatat sumber efeknya — pemain tidak mengira bug. Sumber:
    https://oxogames.gg/en/articles/epic-seven-new-hero-nil-poisons-allies-and-enemies/
154. Kebangkitan hero lama transparan (scan 18 Des 2026): panel
    Euphoria/uncap menampilkan stat/skill sebelum vs sesudah,
    material + sisa sesudah naik sebelum konfirmasi, hero yang
    sudah bangkit tidak bisa dibayar dobel, dan save lama hero itu
    tetap terbaca sesudah kebangkitan. Sumber:
    https://www.icy-veins.com/gacha/news/reverse-1999-is-going-big-with-its-4-0-celebration/
    https://gbf.wiki/User:Umikin/Timeline
155. Banner panjang + summon gratis jujur (scan 18 Des 2026): banner
    sepanjang versi menampilkan tanggal akhir + sisa hari yang
    sama di lobby/summon/mail, summon gratis per banner tidak
    hangus diam-diam sebelum tanggalnya, hero pilihan gratis
    hanya menampilkan yang belum punya (atau label duplikat jelas),
    dan klaim tidak dobel sesudah relogin. Sumber:
    https://maxcrit.com/news/reverse-1999-version-4-0-december-17-huntsworn-lilya-drake-40-free-summons
    https://www.gematsu.com/2026/12/honkai-star-rail-version-4-8-update-traveler-from-the-film-reel-launches-december-23
156. Emote/papan pesan tidak menutup wajah (scan 18 Des 2026): emote
    lobby/guild dan papan pesan tidak menutupi wajah hero lobby,
    bar energy, atau tombol utama; emote yang belum punya berlabel
    cara dapat, bukan tombol mati tanpa penjelasan. Sumber:
    https://arknights.global/news/5338
157. Bag dua halaman anti-hilang (scan 18 Des 2026): bag kiri +
    figur/gear kanan, perbandingan delta equip tampil sebelum
    pasang, pratinjau tujuan stack sebelum lepas drag, menutup bag
    di tengah drag tidak menghilangkan item, slot kosong berlabel
    nama slot, dan angka jumlah tidak terpotong di HP kecil.
    Sumber: https://cobomakesgames.com/blog/game-inventory-ui-design/
    https://hayao.dev/docs/codex/system-inventory-and-ui
158. Lapisan safe-area terpisah (scan 18 Des 2026): background/
    efek layar penuh sampai tepi, tapi tombol/HUD/mata uang/teks
    terbaca tetap di dalam safe-area notch/home-indicator; diuji
    16:9, HP tinggi, HP kecil, dan teks label terpanjang (Indonesia)
    tanpa overlap/terpotong. Sumber:
    https://dev.to/hano/5-reasons-your-unity-mobile-ui-breaks-across-devices-5a94
    https://www.drizz.dev/post/hud-menu-shop-regression-mobile-games
159. Hero pendukung musim + efek strategi dua sisi (scan 18 Des
    2026 03:51 WIB): hero pendukung musim berlabel jelas milik/
    pinjaman uji, buff musimnya tampil di formasi dan battle, efek
    strategi yang berlaku ke sekutu dan musuh tertulis sebelum
    masuk stage dan ikonnya tampil di kedua pihak selama battle,
    progres 3 misi stage terbaca sebelum dan sesudah run. Sumber:
    https://page.onstove.com/epicseven/GLOBAL/view/11532282
160. Papan universal jujur (scan 18 Des 2026): efek papan akun
    menampilkan total tumpukan semua papan satu angka di sheet
    hero, label "PvE saja" bila tidak berlaku arena/guild, reset
    menampilkan refund material persis sebelum konfirmasi dan
    refund benar-benar utuh; tidak ada hero yang harus dipasang
    ke slot papan supaya efek jalan. Sumber:
    https://www.invenglobal.com/articles/29404/epic-seven-reveals-december-update-featuring-new-element-aether-after-8-years
161. Repeat latar anti-dobel (scan 18 Des 2026): repeat yang jalan
    di latar menampilkan progres + tombol batal yang tidak menutupi
    wajah hero lobby/tombol utama, energy terpotong tepat sekali
    per run yang jalan walau pindah layar/relogin/app dibunuh,
    hero yang sedang repeat terkunci dari battle manual dengan
    label alasan, ringkasan hasil tampil sekali dan tidak hilang
    bila ditutup. Sumber:
    https://gachawiki.info/guides/brown-dust-2/updates/2026-11-27-56th-developer-notes-3-5th-anniversary-update/
162. Node wilayah + upgrade run (scan 18 Des 2026): state node
    peta wilayah (terkunci/siap/selesai + hadiah) terbaca dari
    bentuk+label, pilihan upgrade skill/relik run menampilkan
    efek persis sebelum dipilih dan tumpukan relik run tampil
    selama run, keluar run di tengah tidak menghapus progres
    wilayah permanen. Sumber:
    https://playday.one/2026/12/04/browndust2-operation-christmas-update-live/
163. Token musiman lintas mode (scan 18 Des 2026): sumber token,
    harga shop musim, dan tanggal akhir absolut tampil di shop
    dan di mode pemberi token; sisa token akhir musim dikonversi
    otomatis dengan pemberitahuan jumlahnya, tidak hangus
    diam-diam; satu token musim saja, ikon sama di semua layar
    (gerbang 77). Sumber:
    https://epicsevensteam.com/updates/
164. Teater roster musiman terbaca (scan 18 Des 2026 04:51 WIB):
    kunci elemen musim, jumlah hero siap vs syarat, hero tamu
    pinjaman berlabel bukan milik (gerbang 149), progres babak,
    dan syarat tantangan samping sebelum babak final tampil
    sebelum masuk; hero tidak memenuhi syarat berlabel alasannya,
    bukan hilang diam-diam dari daftar. Sumber:
    http://bittopup.com/article/imaginarium-theater-december-2026-hard-visionary-lunar
165. Arsip cerita + interlude bukan milik (scan 18 Des 2026):
    biaya film arsip, state terkunci/terbuka/selesai, dan label
    cerita hero yang belum dimiliki tampil jelas; membuka arsip
    tidak mengklaim hero sebagai koleksi, progres baca persisten
    sesudah relogin/update, dan hadiah baca pertama tidak dobel.
    Sumber: https://nikkers.cc/updates/2026-12-03
    https://acgch.com/en/news/fgo-christmas-2026-seirei-snowy-night
166. Draft warisan modal + laporan damage (scan 18 Des 2026):
    modal awal run acak dan asal bonus run sebelumnya ditampilkan
    sebelum mulai, lokasi node boss final selalu terlihat di peta
    run, laporan damage per hero jumlahnya cocok total battle,
    dan pilihan acak tidak berubah diam-diam sesudah relogin.
    Sumber: https://oxogames.gg/en/articles/limbus-company-spring-cultivation-30-day-training/
167. Talent pemimpin semua terpasang jujur (scan 18 Des 2026):
    bila batas poin talent pemimpin dihapus, total efek semua
    talent terpasang tampil satu sheet, label berlaku/tidak di
    arena-guild jelas, dan tidak ada cap tersembunyi yang membuat
    talent terpasang diam-diam tidak bekerja. Sumber:
    https://gbf.wiki/User:Umikin/Timeline
168. Cadangan pengisi + angka perisai (scan 18 Des 2026): hero
    cadangan yang mengisi slot kosong hanya bila pemain opt-in,
    berlabel cadangan dan alasannya (terkunci/repeat/cedera),
    sisa perisai tiap unit tampil angka + bar (bukan bar saja),
    dan ikon aura belum punya vs punya-tapi-belum-ditingkatkan
    beda bentuk, bukan cuma beda warna. Sumber:
    https://www.nintendolife.com/news/2026/12/granblue-fantasy-relink-switch-2-update-and-new-outfits-now-available-here-are-all-the-details
169. Kotak hadiah pool terbatas jujur (scan 18 Des 2026 05:51 WIB):
    sisa hadiah pool, status hadiah utama (belum/sudah ketemu),
    syarat reset, dan biaya putar x10/x50 tampil sebelum putar;
    reset hanya sesudah hadiah utama ketemu (kotak awal) atau pool
    kosong (kotak lanjut), sisa isi yang hangus karena reset
    ditampilkan sebelum konfirmasi, putaran tidak dobel sesudah
    relogin, dan item pemulih energy berhenti muncul sesudah kotak
    awal supaya loop farming tidak abadi. Sumber:
    https://gamewith.net/fate-grand-order/78382
    https://fgo.gamepress.gg/nerofest-2019-walkthrough
170. Overclock rasio + rantai buff (scan 18 Des 2026): modifier
    yang konflik saling menonaktifkan dengan alasan terbaca, total
    rasio tampil sebelum masuk, hadiah penuh tercapai di rasio
    tengah (di atasnya gengsi saja, berlabel), normalisasi level
    hero ke cap mode ditampilkan di formasi, buff warisan dan level
    rantai buff sebentuk/sefaksi terbaca dari bentuk+label bukan
    warna saja, tanggal reset rekor dua-mingguan tampil, dan clear
    Overclock yang menghitung clear harian tidak memberi hadiah
    harian dobel. Sumber:
    https://nikkehub.com/en/guide/newbie/overclock
    https://nikkers.cc/updates/2026-12-03
171. Buyback + tempa massal aman (scan 18 Des 2026): tab beli-kembali
    menampilkan harga (= harga jual, tanpa selisih untung) dan sisa
    waktu tiap item, tempa/craft massal menampilkan material
    cukup/kurang dan hasil akhir sebelum konfirmasi, item terkunci/
    favorit tidak pernah masuk jual massal, dan item tidak mampu
    beli ditandai bentuk+label alasan bukan cuma warna merah.
    Sumber:
    https://assetstore.unity.com/packages/2d/gui/relics-of-the-abyss-complete-edition-394180
172. Bonus event hero unggulan transparan (scan 18 Des 2026):
    persen bonus per hero, cap total, drop dasar tanpa bonus, dan
    total sesudah bonus tampil di layar stage sebelum masuk; bonus
    tidak berlaku untuk diamond; EXP dobel hero event menampilkan
    periode berlakunya dan berhenti tepat di akhir event tanpa
    mengurangi EXP yang sudah didapat. Sumber:
    https://oxogames.gg/en/articles/limbus-company-spring-cultivation-30-day-training/
    https://grandorder.gamepress.gg/p/christmas-2026-event
173. Penyiar + subtitle lengkap (scan 18 Des 2026): paket suara
    penyiar bisa dipratinjau dengar sebelum dibuka/dibeli, setiap
    kalimat penyiar dan suara hero punya subtitle yang muat di
    ukuran teks terbesar tanpa menutupi HUD/wajah figur, volume
    penyiar terpisah dari BGM/SFX/suara hero, penyiar tidak
    menimpa suara ultimate, dan bisa dimatikan per mode; setting
    aksesibilitas bisa dicapai dari layar pertama. Sumber:
    https://oxogames.gg/en/articles/limbus-company-spring-cultivation-30-day-training/
    https://itch.io/devlog/1825934/testing-accessibility-options-before-a-uk-release-six-checks-for-small-teams.amp
174. Muatan jaminan dua ambang jujur (scan 18 Des 2026 06:51 WIB):
    counter jaminan summon (muatan dari hero meleset) menampilkan
    angka sekarang + sisa menuju tiap ambang jaminan di bar summon,
    tidak pernah reset diam-diam antar banner, dan jaminan yang
    terpicu benar-benar memberi hero sesuai ambangnya (SSR vs hero
    unggulan dibedakan label). Counter yang berkurang tanpa
    penjelasan = GAGAL. Sumber:
    https://www.mneurix.quest/news/blue-archive-event-raid-planning/
175. Label nasib sesudah banner (scan 18 Des 2026): tiap skin/
    background/hero banner berlabel sejak hari pertama apakah
    masuk toko tukar sesudah banner (dengan tanggal) atau limited
    tidak masuk; label di shop, banner, dan detail item sama
    persis. Limited yang belakangan masuk toko tanpa pengumuman
    awal = GAGAL. Sumber:
    https://www.browndust2.wiki/updates/events/
176. Cap stack angka sekarang/maks (scan 18 Des 2026): status
    berstack menampilkan stack sekarang dan cap-nya (mis. 5/8);
    bila hero pengangkat batas mengubah cap, angka maks berubah
    seketika dan stack di atas cap lama tidak hilang diam-diam
    saat pengangkat mati (turun bertahap/bertahan sampai tick
    berikut, dinyatakan di tooltip). Cap yang hanya diketahui
    dari wiki = GAGAL. Sumber:
    https://maxcrit.com/news/reverse-1999-version-4-0-december-17-huntsworn-lilya-drake-40-free-summons
177. Klaim tangga sekaligus idempoten (scan 18 Des 2026): mode
    tangga boss yang memberi semua hadiah sampai stage tertinggi
    menampilkan ringkasan per stage sebelum/sesudah klaim, tiap
    stage tepat satu kali walau tap dobel/retry, dan stage yang
    belum bersih tidak ikut terbayar. Melengkapi gerbang 95.
    Sumber: https://bluearchive.gg/12-8tue-patch-notes/
178. Skala token + satu arah cahaya + bukti per baris (scan 18 Des
    2026): padding/gap/radius/ukuran font mengikuti skala token
    tertulis (nilai nyasar di luar skala = GAGAL), semua bayangan
    panel/figur menyiratkan satu arah sumber cahaya yang sama,
    ikon sejajar baseline teks pasangannya, dan tiap baris
    checklist QC wajib menyebut bukti (screenshot/angka/selector)
    — "terlihat bagus" tanpa bukti ditolak. Sumber:
    https://overlayqa.com/blog/design-qa-checklist/
    https://skillmd.com/skills/dimmkirr/visual-qa
179. Potret masa lalu label era (scan 18 Des 2026 07:51 WIB): toggle
    Dulu/Sekarang berlabel era yang jelas di detail hero dan lobby,
    stat/skill kedua wujud sama persis dan dinyatakan, wujud yang
    belum dibuka tampil siluet + cara membuka, dan figur masa lalu
    tetap blend penuh (bukan filter sepia tempelan). Sumber:
    https://www.invenglobal.com/articles/29877/reverse-1999-set-to-launch-version-40-carnival-update-on-dec-17
180. Mini-game blok bentuk-bukan-warna (scan 18 Des 2026): blok
    elemen dibedakan bentuk/pola ikon selain warna, timer berhenti
    saat pause/modal/telepon masuk, dan skor/hadiah cap tampil
    sebelum mulai. Warna saja sebagai pembeda = GAGAL. Sumber:
    https://finalweapon.net/2026/12/07/reverse-1999-version-4-0-pa-gur-yv-y-porthaur-release-date/
181. Stamina roster terbaca (scan 18 Des 2026): mode roster lebar
    menampilkan sisa pakai tiap hero (mis. 1/2) di kartu formasi,
    hero trial/pinjaman berlabel bukan milik, dan hero habis pakai
    tidak bisa dipilih dengan alasan tertulis. Sumber:
    https://www.thegamer.com/honkai-star-rail-remove-end-game-pure-fiction-5-0-players-skeptical/
182. Popup tidak kaku (scan 18 Des 2026): popup/modal di layar
    terkecil — judul dan tombol aksi utama selalu terlihat, isi
    panjang scroll di tengah, popup tidak terpotong vertikal, dan
    tombol tutup tidak tertimpa isi. Aksi utama yang harus
    di-scroll dulu untuk ditemukan = GAGAL. Sumber:
    https://dev.to/hano/5-reasons-your-unity-mobile-ui-breaks-across-devices-5a94
183. Keyboard tidak menutupi input (scan 18 Des 2026): form nama
    pemain/guild/chat — keyboard HP tidak menutupi field aktif
    maupun tombol simpan/kirim, layout bergeser tanpa lompat
    (gerbang 57), dan menutup keyboard mengembalikan posisi scroll.
    Sumber: https://nowinddays.com/ai-resources/ios-mobile-qa-rubric/
184. Skeleton cermin layout + anti-flicker (scan 18 Des 2026 08:51 WIB):
    placeholder loading meniru ukuran/jarak/jumlah baris layout asli,
    chrome tetap (judul, nav, tombol) tampil seketika, skeleton hanya
    untuk data; indikator tidak muncul untuk tunggu <400ms dan tidak
    berkedip hilang <500ms; shimmer mati saat kurangi gerak aktif.
    Konten yang lompat sesudah loading = GAGAL (melengkapi gerbang 57).
    Sumber:
    https://new.benhalpern.com/mosmox_studio/empty-states-skeletons-and-loading-indicators-how-an-interface-communicates-while-users-wait-nep
    https://skillmd.com/skills/dragoon0x/canon-states
185. Empty state tiga jenis + satu CTA (scan 18 Des 2026): layar kosong
    dibedakan pertama kali / sesudah dibersihkan pemain / hasil filter
    kosong — masing-masing judul + penjelasan + SATU aksi utama yang
    relevan (mulai, pulihkan, reset filter), bukan layar blank dan
    bukan daftar tombol. Filter kosong tanpa jalan reset = GAGAL.
    Sumber: https://anonymous.com.sg/ui-design/empty-states-and-loading/
186. Bulk select bag aman (scan 18 Des 2026): mode pilih banyak di bag
    punya pilih-semua per tab/kategori, item terkunci/favorit/terpasang
    tidak pernah ikut terpilih, total hasil (gold/material) tampil
    sebelum konfirmasi, dan keluar mode tanpa menjual apa pun.
    Terpilih diam-diam = GAGAL. Melengkapi gerbang 139/171.
    Sumber: https://forums.larian.com/ubbthreads.php?ubb=printthread&Board=87&main=98535&type=thread
187. Quantity picker shop jujur (scan 18 Des 2026): pemilih jumlah
    berhenti di maks yang benar-benar bisa ditransaksikan (uang, stok,
    ruang bag — yang terkecil), baris alasan menyebut penghalang
    pertama (tidak cukup gold / bag penuh / stok habis), total di daftar
    dan di tombol konfirmasi dihitung pembulatan yang sama persis.
    Total beda antara daftar dan konfirmasi = GAGAL.
    Sumber: https://gridwright.store/blog/shop-screen-buy-sell-rpg-ui
188. Indikator mode khusus jujur (scan 18 Des 2026): battle paradoks
    berlabel tim preset + tanpa energy sebelum masuk; asuransi raid
    menampilkan sisa 1x hari ini dan tier yang dibayar bila kalah;
    dobel akhir pekan menampilkan jam berakhir lokal; hero gratis
    potensial maks berlabel bukan dari summon + nasib sesudah event.
    Keadaan khusus yang hanya diketahui sesudah masuk = GAGAL.
    Sumber:
    https://arknights.fandom.com/wiki/Paradox_Simulation
    https://bluearchive.wiki/wiki/Total_Assault
    https://earlygg.com/news/nikke-december-2026-patch-banners-events
189. Arah hadap battle semua figur (teguran Zulfan 18 Des 2026
    09:19 WIB "masih ada yg kebalik"): party kiri wajib badan/wajah/
    senjata menghadap kanan atau depan-kanan, musuh kanan menghadap
    kiri atau depan-kiri. Audit contact sheet berlabel SEMUA hero
    battle + SEMUA musuh/boss yang bisa tampil, bukan contoh;
    daftar flip per ID diperbarui dari sheet itu. Satu figur jelas
    membelakangi lawan = GAGAL.
190. Ketajaman backing canvas + aset (teguran Zulfan 18 Des 2026
    "masih banyak yg blur heronya"): canvas backing fisik wajib
    di atas resolusi virtual (render scale per kualitas, teks
    diraster pada skala itu) supaya figur tidak di-upscale dari
    540p di HP DPR tinggi; aset figur sumber minimal ~2x ukuran
    tampil logis, filter linear, tanpa upscale blur sebagai
    perbaikan. Dibuktikan crop hero 100% + angka canvas backing
    vs CSS. Figur lunak padahal aset sumber tajam = GAGAL.
191. Shield darah putih proporsional (perintah Zulfan 18 Des 2026
    09:19 WIB): shield skill tampil sebagai segmen putih menutup
    isi bar HP, lebar persis shield/maxHp (cap selebar isi HP),
    semua unit hero + musuh, angka Shield tetap terbaca di atas
    bar. Shield hanya segmen cyan di ruang kosong / angka tanpa
    segmen putih = GAGAL.
- 192. Roster preview: klik kartu hero HANYA mengganti preview kanan (scene tetap Roster, scroll tidak reset); masuk full menu hero hanya lewat bar Preview di bawah preview. Klik nyata kartu lain + bar Preview wajib dibuktikan.
- 193. Arrange Party: fungsi dijelaskan di UI (urutan = posisi battle depan→belakang, giliran dari SPD); klik kartu di Arrange memilih/mengganti slot terpilih, bukan full preview; equipment terpakai tampil 4 ikon gear mentok kanan baris sebelah kanan nama, slot kosong berlabel slot jelas.
- 194. Navigasi stack: Back dari full menu hero kembali ke layar asal persis (Arrange/roster + filter + hero terpilih + posisi scroll), bukan keluar bar hero. QC klik nyata pergi-pulang.
- 195. Loadout Arrange lengkap (perintah Zulfan 18 Des 2026 09:49 WIB): baris Arrange Party menampilkan SEMUA yang dipakai hero mentok kanan — 4 equipment, Kartu Kekuatan, Spirit, Relik, Relik Class, Pusaka — ikon gambar asli terbaca, level/varian di bawah ikon, slot kosong berlabel (CARD/SPRT/RELIC/CLASS/PUSAKA), legenda urutan ikon di teks bantuan. Pendamping tim (Beast) tidak diduplikasi per hero. Bar luas kosong padahal loadout ada = GAGAL.
- 196. Back semua layar + tombol kanan (teguran Zulfan 18 Des 2026 09:50 WIB Crown Chronicle/Mirror Messages): tombol Back wajib utuh terlihat di bawah top bar (plate tidak masuk zona bar 0-54), z-order di atas konten scroll, hitArea penuh; Back kembali ke layar pemanggil persis (masuk langsung submode dari drawer/Hub = kembali ke pemanggil, bukan Crown Chronicle home; lewat home = kembali home). Tombol kanan baris (Open/Buka) inset dari tepi kanan + zona badge/scrollbar, label utuh. Audit klik nyata semua scene ber-Back + Crown direct/via-home.
- 197. Bar boss/mode gede rapat (perintah Zulfan 18 Des 2026 09:53 WIB Daily Dungeon): bar boss besar, rapat, 1 layar landscape muat 3 boss utuh, boss lebih banyak scroll bawah; tombol tambahan (beli kesempatan) di dalam bar yang sama, bukan baris terpisah yang menjauhkan bar. Pola rowBig dipakai mode boss sejenis.
- 198. Bag isi jujur (teguran Zulfan 18 Des 2026 09:53 WIB Bag 0 items): saringan sekunder rarity/New tidak boleh menjebak Bag kosong persisten — masuk Bag segar/ganti kategori meresetnya; judul kept/total konsisten hitungan rarity; All menampilkan semua kategori (gear+Kartu Kekuatan+Spirit/Beast+Relik); kosong karena saringan berlabel + tombol Reset; ikon gear/spirit/relic gambar asli muncul.
197. Subtitle/caption terukur (scan 18 Des 2026): dialog/cutscene maks
    2 baris, ±40 karakter per baris, nama pembicara saat berganti,
    latar subtitle bisa diatur pemain (0–100% opacity), ukuran teks
    dialog bisa diperbesar tanpa clip/overlap UI penting; bunyi penting
    (ultimate siap, boss fase) punya penanda visual, bukan suara saja.
    Subtitle dibakar ke video/gambar sampai tidak bisa diubah = GAGAL.
    Sumber: https://unity.com/blog/video-game-accessibility-basics
    https://appscale.blog/en/blog/game-accessibility-subtitles-colourblind-remapping-one-handed-2026
198. Fokus bag sesudah sort/filter/equip (scan 18 Des 2026): filter
    mengubah tampilan saja, bukan indeks slot asli; sort satu transaksi;
    sesudah equip/sort/filter, fokus dan posisi scroll kembali ke item
    yang sama, atau ke slot valid berikutnya bila item hilang dari
    filter — pemain tidak kehilangan tempat tanpa penjelasan. Melengkapi
    gerbang 40/72. Sumber:
    https://gameportalscript.com/blog/html5-2d-inventory-system
    https://uipeeps.com/resources/inventory-ui-wireframe
199. Ikon state aura + zoom fashion (scan 18 Des 2026, Granblue Relink
    2.1.1 + Arknights 17 Des): aura/talent belum diperoleh vs belum
    ditingkatkan beda ikon bentuk + label, bukan cuma redup; pratinjau
    skin/outfit zoom bawaan menampilkan figur utuh (wajah dan kaki tidak
    terpotong) di kedua orientasi sebelum pemain membeli. Sumber:
    https://www.nintendolife.com/news/2026/12/granblue-fantasy-relink-switch-2-update-and-new-outfits-now-available-here-are-all-the-details
    https://arknights.global/news/5338
200. Shield vs status/fixed damage konsisten (scan 18 Des 2026, Limbus
    17 Des): damage status (racun/bakar/pendarahan), fixed damage, dan
    skill memperlakukan shield, negasi, dan HP-gating boss dengan aturan
    satu yang tertulis dan diuji per jenis damage — bukan beda diam-diam
    per jalur kode. Encounter tidak bisa selesai karena interaksi shield
    = GAGAL. Sumber:
    https://xpgained.co.uk/patch-notes/limbus-company-schemacraft-fixes-dec-2026
201. Idle carryover + pratinjau pasti (scan 18 Des 2026): klaim hadiah
    idle/dispatch tidak membuang sisa waktu di bawah interval, isi
    hadiah berikutnya bisa dipratinjau dan tidak berubah sesudah
    ditampilkan, cap simpan dan jam penuh tampil. Sisa menit hangus
    diam-diam = GAGAL. Sumber: https://docs.gs2.io/microservices/idle/
202. Roster lock raid berlabel (scan 18 Des 2026, Nikke Union Raid):
    bila roster/anggota guild terkunci selama raid/musim, label kunci +
    jam buka kembali tampil sebelum pemain masuk/mengubah, dan tombol
    yang terkunci menyebut alasannya. Terkunci tanpa penjelasan = GAGAL.
    Sumber: https://earlygg.com/news/nikke-december-2026-patch-banners-events
- 199. Daftar tanpa bar kosong sisa scroll (teguran Zulfan 18 Des 2026 09:55 WIB Expedition/Hunt/Spire): scroll berhenti di isi terakhir (art raksasa tidak menggelembungkan content height), culling menyembunyikan container rekursif supaya panel tidak render kosong di posisi asal, tidak ada placeholder bar kosong; isi 3 bar per layar landscape, sisanya scroll bawah. Audit scroll mentok bawah semua daftar.
- 200. Ukuran bar global terbaca HP (perintah Zulfan 18 Des 2026 10:01 WIB): bar daftar utama minimal ~72-96px logis landscape, ikon >=52px, judul >=16px, deskripsi >=13px, tombol >=44px tinggi; daftar panjang scroll, bukan bar dikecilkan sampai tidak terbaca. Audit Equipment/Crown/Quest/Hunt/Spire/Expedition/Daily + daftar item sejenis.
- 203. Audit Back SEMUA scene/bar (perintah Zulfan 18 Des 2026 10:10 WIB "tombol Back lihat di semua bar/layar siapa tau masih ketutup"): tiap scene/layar/modal ber-Back di-screenshot satu-satu, bounds Back diukur vs topbar/konten/badge/scrollbar (plate utuh di bawah bar 0-54, tidak ditimpa objek depth lebih tinggi, tidak menimpa judul/konten), lalu Back DIKLIK NYATA tiap layar dan tujuan diverifikasi = layar pemanggil persis navigation stack (termasuk Crown direct vs via-home, HeroDetail dari Arrange/Roster/Bag, Equipment dari HeroDetail/Bag, Bond, dialog summary, hasil battle training). Back hilang/ketutup/salah tujuan satu saja = GAGAL. Melengkapi gerbang 194/196/71.
- 204. Scroll drag bukan klik (screenshot Zulfan 18 Des 2026 Equipment Dawnfang): menyeret daftar scroll TIDAK boleh memicu item/tombol/baris di bawah jari. Klik hanya tap diam: gerak <= ambang drag logis (bukan piksel mentah canvas berskala render), durasi singkat, dan sesudah drag melewati ambang klik ditekan sampai pointerup + jeda singkat. Zona baris yang membuka detail di pointerdown = GAGAL; wajib tap-on-release. Audit drag nyata mouse + touchscreen di semua daftar scroll (Equipment/Bag/Roster/Shop/Hunt/Crown/dll) + tap diam tetap membuka detail. Melengkapi gerbang 52/85/96.
- 205. hitArea seluruh visual (screenshot Zulfan 18 Des 2026 Lobby Background harus klik pinggir kiri): area klik kartu/tombol/bar = seluruh bagian visualnya, tengah dan tepi sama-sama berfungsi. hitArea container Phaser 4 dihitung dari pojok kiri-atas (0,0,w,h); Rectangle negatif/geser yang memindahkan area klik keluar visual = GAGAL. Audit klik nyata tengah + tepi kiri/kanan/atas/bawah kartu/tombol/bar (bg picker, dock, panel lobby, node chapter, drawer, bar daftar) dan ukur hitArea vs bounds visual.
- 206. More Menu kategori + Mode satu bar + dock besar (screenshot Zulfan 18 Des 2026 More Menu kerikil): menu lain TIDAK boleh grid puluhan sel kecil tidak jelas. Generalisasi jadi kategori bar khusus besar (ikon >=52px, judul >=17px, deskripsi isi kategori jelas, jumlah isi), klik kategori membuka isi kategori sebagai bar besar scroll; semua mode permainan terkumpul di satu bar Mode di lobby; dock bawah kiri lobby diperbanyak rapi dengan ikon besar terbaca + label jelas. Sel kecil kerikil / isi kategori tidak jelas = GAGAL. Melengkapi gerbang 200.
- 207. Gerakan lobby natural + ukuran figur nyata (screenshot Zulfan 18 Des 2026 gerakan lobby jelek; Figure Size 19 vs 100 sama besar): figur lobby bergerak dengan tool animasi skeletal sungguhan (Rigby2D idle) atau napas figur utuh sangat halus berjangkar kaki; DILARANG sway sudut/getar/squash/parallax menggeser figur sampai kaki meluncur/ngambang, slice potongan, dan animasi idle berkala yang berlebihan. Kaki napak bayangan kontak diam di tempat selama idle. Slider Figure Size 1-100 wajib skala nyata monoton: 19 jauh lebih kecil dari 100, 100 gede banget (mendekati selayar) tanpa cap yang menyamakan nilai berbeda, kaki/grounding tetap benar, tersimpan dan terbaca sesudah restart. Dibuktikan video lobby beberapa hero + screenshot 19 vs 100 + angka bounds figur.
- 208. Audit semua elemen sebelum lapor (perintah Zulfan 18 Des 2026 "kalau belum bisa semua jangan kasih laporan, audit semua elemen"): preview/laporan hanya sesudah semua fix + audit elemen tuntas dan QC lolos; kekurangan yang bisa diperbaiki wajib nol. Satu elemen belum diaudit = belum boleh lapor selesai.
- 209. Figur/avatar semua hero lengkap (screenshot Zulfan 18 Des 2026 Yuna lobby avatar huruf Y + preview kosong): tiap hero wajib figur lobby utuh, figur battle, kartu, thumb/avatar wajah, dan rig yang benar-benar TAMPIL di layar pemilih/lobby/battle/kartu — bukan cuma file ada di repo. Tekstur belum termuat wajib diantre on-demand dan dirender ulang begitu tiba; fallback huruf inisial/figur kosong/preview background saja = GAGAL. Audit aset per hero (heroes/heroes-cut/battle-figures/cards/cards-thumb/rig/skill-icons) + screenshot pemilih hero untuk hero yang sebelumnya fallback.
- 210. Pemain baru tanpa hero awal (perintah Zulfan 18 Des 2026 roster awal UR): save baru TIDAK dikasih hero apa pun (owned/party/formation kosong, roster kosong jujur), tutorial wajib diikuti berurutan (nama -> prolog tanpa skip -> summon diamond awal -> battle tutorial -> lobby) dan tidak bisa dilewati/dibypass ke lobby sebelum selesai, diamond awal cukup untuk summon yang menjamin hero main didapat dari summon itu (bukan hadiah diam-diam), party/formation terisi sesudah summon. Save lama tidak rusak: migrasi menandai tutorial selesai untuk save yang sudah punya hero/progres, owned/gems/progres tidak berubah. Audit save baru bersih + save lama contoh.
- 211. Beast dihilangkan total, Spirit saja (screenshot Zulfan 18 Des 2026 Beast summon monster enemy): tidak ada UI/summon/formasi/battle stack/bag/mode Beast yang tampil atau bisa dipilih; pendamping hanya Spirit (satu lingkaran/stack/skill, tanpa mode Auto gantian Beast). Save lama bermigrasi aman: tiap Beast dimiliki berubah jadi Spirit setara rarity/elemen (atau kompensasi setara) tanpa hilang nilai, companion terpilih pindah ke Spirit, save tidak rusak. Audit grep UI Beast + screenshot Summon/Formasi/Battle/Bag + migrasi save contoh ber-Beast.
- 212. Pool summon anti-bocor hero skin/event (screenshot Zulfan 18 Des 2026 summon skin hero tidak di event bocor): hero varian skin/event (eventVariant) HANYA keluar dari banner event terjadwal yang sedang menampilkan hero itu (featured UR/SSR banner aktif), tidak dari Normal/Premium/Diamond/Friendship/Faction Archive/banner non-hero/jaminan muatan banner standar/tiket/selector standar. Audit pool semua banner secara deterministik (daftar pool per banner = 0 eventVariant di luar event aktif; pool event aktif hanya featured terjadwal) + simulasi roll.
- 212b. Klarifikasi pool event (Zulfan 18 Des 2026): banner event BOLEH memberi SSR biasa (non-event) juga, bukan cuma SSR/UR event; yang dilarang hanya summon biasa (Normal/Premium/Diamond/Friendship/Archive) memberi hero event/skin. Pool event = UR featured terjadwal + SSR featured terjadwal + SSR biasa + SR/R/N biasa; varian event banner lain tidak ikut.
- 213. Teks/panel scroll tidak kepotong (screenshot Zulfan 18 Des 2026 Announcements teks kepotong bawah kartu, scrollbar aneh): semua kartu/panel berteks memakai tinggi dinamis mengikuti isi terukur (wordWrap + tinggi teks), teks tidak keluar/kepotong tepi kartu, scrollbar hanya tampil bila isi benar-benar meluber, thumb proporsional di jalur rapi tidak menimpa teks/tombol. Audit Announcements + semua panel/kartu scroll, screenshot + ukur bounds teks vs kartu.
- 213b. Bar teks dinamis per isi (Zulfan 18 Des 2026 tulisan keluar bar banyak): bar digedein, tinggi TIDAK digeneralisasi sama semua — tiap bar/announcement/row tinggi mengikuti panjang isi terukur (pendek = pendek, panjang = tinggi), padding atas-bawah cukup, teks tidak keluar bar. Audit semua bar teks (Announcements, Crown row/rowBig/note, LiveOps, mailbox, quest, bag, roster detail, modal) dengan ukur bounds teks vs panel + screenshot.
- 213c. Semua bar adaptif situasi (Zulfan 18 Des 2026): ukuran bar tidak disamakan — besar/kecil/panjang/pendek mengikuti isi dan fungsi tiap bar (judul+isi+tombol+ikon terukur), tidak ada teks keluar, tombol tidak menimpa teks, bar pendek tidak membuang ruang, bar panjang tidak kepotong. Audit layout semua bar di semua scene (bounds teks/tombol vs panel) + screenshot.
- 214. Layak main / cari kesalahan sendiri (Zulfan 18 Des 2026): audit semua elemen sendiri sampai game layak main; jangan hapus game tanpa bukti audit, jangan laporan setengah. Gerbang layak: pemain baru bisa tutorial->summon->battle->lobby tanpa buntu; semua scene ber-Back benar; tidak ada teks keluar bar; klik/drag/hitArea benar; summon pool bersih; Beast hilang; save lama aman; error console 0; screenshot semua layar utama dilihat. Kekurangan yang bisa diperbaiki wajib nol sebelum laporan.
- 215. Voice natural, bukan suara AI robot (perintah Zulfan 18 Des 2026): voice hero wajib tool TTS/voice-acting natural gratis berlisensi jelas (Kokoro-82M Apache-2.0 / Chatterbox MIT; F5/XTTS non-komersial dilarang untuk rilis), suara beda per karakter (voice bank + speed/pitch wajar), baris ultimate/lobby/dialog digenerate ulang, mastering loudnorm peak <= -3 dBTP anti-ngeprek, audit speaker: LUFS/true-peak/durasi/sample-rate tiap file + dengar/verifikasi file tidak clipping/hening. Piper lama yang terdengar robot = GAGAL bila pengganti natural bisa jalan. Announcer TTS perangkat wajib label jujur.
- 216. Tooltip + deskripsi banner dua orientasi dan benar isinya (scan
  18 Des 2026, Brown Dust 2 resource update 17 Des memperbaiki tooltip
  help step-up draw yang tidak tampil benar di portrait + deskripsi
  banner anniversary yang salah): tooltip help semua banner/summon
  tampil utuh di portrait DAN landscape, dan deskripsi banner persis
  sama dengan pool, pity, dan tanggal aktualnya. Deskripsi menjanjikan
  hero/pity yang tidak ada di pool = GAGAL. Sumber:
  https://dotgg.gg/brown-dust-2/%f0%9f%93%a2december-17-utc-resource-update-notice/
- 217. Sticky topbar/dock tidak menelan ujung scroll (scan 18 Des 2026):
  item pertama dan terakhir tiap daftar scroll utuh terlihat dan bisa
  diklik, padding atas/bawah daftar minimal setinggi bar sticky yang
  menimpanya; header/footer lengket menutupi baris pertama/terakhir =
  GAGAL. Sumber: https://skillmd.com/skills/dimmkirr/visual-qa
- 218. Warna semantik konsisten dari token tema (scan 18 Des 2026): aksi
  positif, destruktif, dan batal memakai warna+bentuk yang sama di
  semua layar dan berasal dari palet tema; tombol hapus berwarna sama
  dengan tombol konfirmasi, atau warna acak di luar palet = GAGAL.
  Sumber: https://skillmd.com/skills/dimmkirr/visual-qa
- 219. Sisa poin/token event diperingatkan sebelum hangus (scan 18 Des
  2026): sebelum event berakhir, sisa poin tukar pemain + tanggal tutup
  penukaran tampil jelas (lobby/mailbox/banner event); poin hangus
  tanpa pernah diperingatkan = GAGAL. Sumber:
  https://www.browndust2.wiki/updates/events/
- 220. Kompensasi + pengumuman gangguan berkedaluwarsa terlihat (scan
  18 Des 2026): hadiah kompensasi/maintenance di mailbox menampilkan
  tanggal hangus klaimnya, dan banner pengumuman gangguan tidak
  menutupi tombol penting lobby. Klaim hangus diam-diam = GAGAL.
  Sumber: https://ascii.jp/en/elem/000/004/459/4459882/
- 221. State quest terbaca tanpa label (scan 18 Des 2026, studi kasus UI
  quest RPG mobile): kartu quest Claim/Claimed/Locked beda warna DAN
  bentuk/track progres sebelum teks dibaca; shell sama hanya ganti
  label sampai baris "Claimed" terlihat rusak = GAGAL. Sumber:
  https://www.ferryworks.space/en/work/game-quest
- 222. Ikon hadiah bisa ditanya + Claim All (scan 18 Des 2026): tiap
  ikon hadiah/quest/shop tap = kartu info sama (nama, jumlah dimiliki,
  kegunaan, tempat farm); bila >=2 hadiah siap klaim ada Claim All;
  hasil klaim banyak diringkas satu layar Obtained, bukan toast
  beruntun yang terlewat. Sumber:
  https://www.ferryworks.space/en/work/game-quest
- 223. Hit zone lebih besar dari visual, min 44dp (scan 18 Des 2026,
  RuneScape Mobile): target tap interaktif minimal 44x44pt/48dp,
  area sentuh boleh lebih besar dari gambar tombol, tap sedikit
  meleset tetap diterima bila tidak ada elemen lain di dekatnya.
  Melengkapi gerbang 205 (hitArea seluruh visual). Sumber:
  https://dev.to/oceanviewgames/mobile-ui-design-for-complex-games-lessons-from-runescape-mobile-2928
- 224. UI kontekstual, bukan semua panel sekaligus (scan 18 Des 2026,
  RuneScape Mobile): layar battle hanya HUD battle, layar bag hanya
  bag+gear, panel sosial menyusut di battle; memampatkan semua panel
  ke satu layar sampai figur/wajah tertutup = GAGAL. Sumber:
  https://dev.to/oceanviewgames/mobile-ui-design-for-complex-games-lessons-from-runescape-mobile-2928
- 225. Pratinjau drag bag + tidak hilang saat tutup (scan 18 Des 2026,
  inventaris Mytheria 5 versi): menyeret item menampilkan slot tujuan
  sebelum dilepas, menutup bag di tengah drag tidak menghilangkan
  item, figur di bag adalah figur+gear asli pemain dengan lantai/
  bayangan kontak (bukan gambar generik melayang). Sumber:
  https://cobomakesgames.com/blog/game-inventory-ui-design/
- 226. Matriks state lengkap (scan 18 Des 2026, checklist UI mobile
  Desember 2026): tiap tombol/tab/kartu/slot punya state default,
  pressed, disabled, selected, locked, empty, new, dan owned yang
  beda terbaca dari bentuk+warna sebelum label; state yang hilang
  atau sama persis dengan state lain = GAGAL. Sumber:
  https://toziagency.com/blog/mobile-game-ui-art-checklist/
- 227. Popup tidak kaku (scan 18 Des 2026): popup/modal wajib
  header dan footer (judul + tombol aksi) tetap terlihat, isi
  tengah scroll; popup lebih tinggi dari layar kecil sampai tombol
  aksi terpotong tanpa scroll = GAGAL. Sumber:
  https://dev.to/hano/5-reasons-your-unity-mobile-ui-breaks-across-devices-5a94
- 228. Skala teks besar (scan 18 Des 2026): pada ukuran teks
  terbesar (setelan teks game / font scale HP sampai 200%) baris
  dan tombol tumbuh mengikuti teks, tidak clip, tidak overlap,
  badge/counter tidak overflow keluar wadahnya = syarat lolos.
  Sumber: https://quality-assurance.cc/en/blog/layout-testing-different-screens-09-07/
- 229. Gerak hadiah terbaca (scan 18 Des 2026): hadiah mata
  uang/material terbang ke counter-nya dan counter memberi punch
  kecil, bukan angka berubah diam tanpa jejak; mode reduced motion
  mematikan terbang/punch dan tetap menampilkan ringkasan Obtained.
  Hadiah masuk tanpa umpan balik visual apa pun = GAGAL. Sumber:
  https://toziagency.com/blog/mobile-game-ui-art-checklist/
- 230. Kontras di background ramai + cahaya terang (scan 18 Des
  2026): teks dan ikon di atas background lobby/battle yang ramai
  tetap terbaca di kecerahan HP rendah dan cahaya luar ruang;
  bila perlu plate/outline/shadow di belakang teks. Teks menyatu
  dengan background = GAGAL. Sumber:
  https://toziagency.com/blog/mobile-game-ui-art-checklist/
- 231. Loading jujur + bisa main sambil unduh (scan 18 Des 2026,
  Apple HIG Loading): tampilkan sesuatu secepatnya, progres
  determinate (persen/bar terukur) bila lama loading bisa
  dihitung, tips/lore/fitur baru saat menunggu lama, aset besar
  diunduh di latar dan pemain bisa memakai bagian game yang
  sudah siap. Layar kosong diam / spinner tanpa progres untuk
  loading panjang = GAGAL.
  Sumber: https://developer.apple.com/design/human-interface-guidelines/loading
- 232. Scroll bersarang dilarang + gesture berpenanda (scan 18 Des
  2026, mobile game UX): satu wilayah scroll utama per layar,
  panel di dalam panel yang sama-sama scroll = GAGAL; gesture
  (swipe/drag/long-press) pertama kali penting wajib diajari di
  konteksnya (ghost finger / panel mengintip), gesture tanpa
  penanda visual apa pun = fitur tidak ditemukan = GAGAL.
  Sumber: https://gamedesign.gg/articles/mobile-game-ux-design/
- 233. Daftar tidak dibangun ulang di bawah jari (scan 18 Des
  2026, mobile portrait UI): list/panel hanya render ulang saat
  data benar-benar berubah, bukan timer berkala; tap yang sedang
  berjalan tidak boleh mengenai elemen yang baru diganti DOM-nya.
  Kedip/lompat daftar saat disentuh = GAGAL.
  Sumber: https://skillmd.com/skills/felixarvid2/mobile-portrait-game-ui
- 234. Inventaris menjawab jumlah + lokasi (scan 18 Des 2026,
  Granblue QoL 9 Des): halaman weapon/summon/equip/artefak
  menampilkan jumlah dimiliki dan di tas/slot mana tersimpan
  (popup lokasi), artefak/equip bisa difilter dan diurutkan/
  diranking. Item terlihat tapi tidak ketemu tempatnya = GAGAL.
  Sumber: https://gbf.wiki/User:Umikin/Timeline
- 235. Hasil summon bisa lanjut + tujuan terlihat di pilih tim
  (scan 18 Des 2026, P5X 5.0): halaman hasil 10-draw punya tombol
  10-draw berikutnya langsung (biaya + pity tampil terkonfirmasi
  ulang sebelum jalan, bukan diam-diam memotong); challenge
  goals mode tantangan tampil di layar pilih formasi, bukan
  hanya di halaman event. Pemain harus bolak-balik menu untuk
  tahu tujuan = GAGAL.
  Sumber: https://www.p5x-sea.com/news/en/view/20261216/63f77d85.html
- 236. Mode foto bersih total (scan 18 Des 2026): hide UI menyembunyikan
  SEMUA UI termasuk chrome mode foto itu sendiri saat jepret, ekspor PNG
  bersih tanpa watermark paksa (logo game toggle opsional), tidak ada data
  pribadi (uid/email/nama chat) ikut terbakar, dan keluar mode foto
  mengembalikan visibilitas tiap elemen persis seperti sebelum masuk —
  elemen yang tadinya sembunyi tidak tiba-tiba muncul. Dibuktikan jepret
  lobby + tengah ultimate di HP. Sumber:
  https://bugnet.io/blog/designing-photo-modes-players-actually-use
- 237. Counter pity/jaminan selalu tampil (scan 18 Des 2026, Arknights
  17 Des + pity UI): banner summon menampilkan counter berjalan menuju
  jaminan (sisa pull ke jaminan rate-up/rarity) tanpa perlu membuka panel,
  aturan reset (pull rarity apa yang mereset) dan berbagi/terpisah antar
  banner tertulis di banner itu sendiri. Counter yang hanya ada di halaman
  bantuan atau aturan reset yang tidak dinyatakan = GAGAL. Tetap tanpa
  teks persen di summon (aturan Zulfan); yang ditampilkan hitungan pull.
  Sumber: https://arknights.global/news/5338
  https://teemo.dev/game-design/concepts/gacha-games/systems/pity-and-player-protection-systems/
- 238. Laporan offline/patroli jujur (scan 18 Des 2026): layar pulang
  menampilkan durasi pergi, berapa jam yang benar-benar terhitung (cap
  dinyatakan di muka, bukan ditemukan pemain), rate hasil per jam, dan
  rincian dapat apa; klaim tepat sekali (tap dobel/tutup-buka tidak
  menggandakan), hasil disimpan terpisah sampai diklaim (tidak diam-diam
  masuk saldo), dan rate online vs offline dihitung formula yang sama —
  pembulatan per detik yang membuat online lebih untung diam-diam = GAGAL.
  Sumber: https://phaser.io/tutorials/game-mechanics/idle-progress
- 239. Ikon status 5 tes ukuran tampil (scan 18 Des 2026): tiap ikon
  buff/debuff/status diuji di ukuran tampil asli, bukan zoom — (1) siluet
  satu warna tetap terbaca, (2) anggaran 3–4 warna, (3) kontras lolos di
  background gelap/abu/terang, (4) gutter transparan antar ikon supaya
  glow tidak makan tetangga, (5) frame beku animasi tetap terbaca (animasi
  tidak boleh jadi penopang identitas). Diuji contact sheet satu set di
  ukuran asli. Sumber:
  https://siriusforge.itch.io/status-effect-buff-icons-16x16-137-animated-pixel-icons/devlog/1846486/status-icons-that-read-at-16x16-the-5-tests-we-run-on-every-icon
- 240. Preview skin utuh + penanda aura/perisai berbentuk (scan 18 Des
  2026, Arknights fashion zoom + Relink aura/shield): preview skin/outfit
  membuka di zoom default yang menampilkan figur UTUH (kepala sampai kaki,
  senjata/sayap tidak kepotong) di kedua orientasi, zoom pilihan pemain
  diingat per layar; penanda perisai/aura di battle dibedakan dari bentuk
  + ikon, bukan warna saja, dan terbaca saat figur bertumpuk efek.
  Sumber: https://arknights.global/news/5338
  https://www.nintendolife.com/news/2026/12/granblue-fantasy-relink-switch-2-update-and-new-outfits-now-available-here-are-all-the-details
- 241. Integritas leaderboard/arena (scan 18 Des 2026 15:51 WIB,
  Brown Dust 2 ban 31 akun hasil battle dimanipulasi): skor/rank tidak
  pernah dipercaya dari angka kiriman client — hasil dihitung ulang atau
  diverifikasi (replay seed gerbang 81, token run dari server, cek
  plausibility: skor mustahil untuk stage itu, durasi di bawah minimum,
  lompatan jauh dari riwayat pemain). Board yang tidak bisa diverifikasi
  dilabeli kasual/tidak terverifikasi, bukan dicampur board resmi;
  hadiah rank ditahan sampai entri teratas ditinjau. Entri curang bisa
  dihapus tanpa menghapus akun (sebagian kasus bug, bukan cheat), alasan
  penghapusan dicatat, dan ada jalur banding — auto-hapus karena "terlalu
  bagus" tanpa bukti independen = GAGAL. Sandbagging (kalah sengaja
  menurunkan rating) diperlakukan sama seriusnya dengan skor palsu.
  Sumber: https://safeguard.sh/resources/blog/leaderboard-and-score-submission-integrity
  https://blog.levelup360hq.com/blog/anti-cheat-leaderboards
  https://browndust2meta.com/news/
- 242. Konflik save dua perangkat/tab (scan 18 Des 2026): save membawa
  nomor revision; penulisan wajib menyebut revision yang dibaca
  (optimistic concurrency) dan ditolak bila revision sudah maju —
  perangkat basi tidak pernah menimpa progres lebih baru diam-diam.
  Penyelesaian per field: progres monoton (stage tertinggi, bintang,
  hero dimiliki) digabung union/maks; saldo mata uang TIDAK dijumlah dari
  dua total dan tidak diambil maks (dua-duanya menciptakan/menghilangkan
  uang) — saldo mengikuti ledger operasi; cabang yang tidak bisa digabung
  ditanyakan ke pemain dengan beda bermakna (chapter, level, waktu main,
  label perangkat), bukan cuma timestamp. Save dipecah per kunci
  (progres/setting/bag) supaya konflik satu bagian tidak menyeret semua.
  Diuji: dua tab bersamaan, HP offline lalu online, tab background
  sehari lalu menyimpan. Melengkapi gerbang 46. Sumber:
  https://multiconnectcloud.com/cloud-save-two-devices-conflicting-saves/
  https://docs.xbox.com/services/playfab/player-progression/game-saves/conflicts
- 243. Riwayat summon + mata uang terpisah (scan 18 Des 2026): riwayat
  pull bisa dibuka maksimal 2 tap dari banner (tanggal, banner, hasil,
  counter pity/jaminan saat itu, biaya) dan tidak hilang saat banner
  berakhir; diamond gratis dan berbayar ditampilkan terpisah di summon
  dan shop (menggabungkannya pola gelap); total belanja bulan ini
  terlihat di Pengaturan → Akun tanpa berburu menu. Tetap tanpa teks
  persen di summon (aturan Zulfan) — yang diaudit catatan pull dan
  kejujuran counter (gerbang 83/237), bukan persen. Riwayat yang hanya
  ada selama banner hidup atau saldo gabungan tanpa rincian = GAGAL.
  Sumber: https://teemo.dev/game-design/concepts/gacha-games/systems/fostering-trust-and-community/
  https://teemo.dev/game-design/concepts/gacha-games/systems/ux-ui-and-accessibility/
- 244. Insiden keamanan + downtime panjang (scan 18 Des 2026, Granblue/
  Cygames Des 2026: akses tidak sah, migrasi server, layanan berhenti
  berhari-hari): ada rencana tertulis satu halaman — contain dulu
  (cabut key/token bocor, matikan endpoint rentan, rotasi kredensial),
  simpan log/bukti sebelum bersih-bersih, timeline kejadian dicatat.
  Ke pemain dinyatakan faktual: apa yang terjadi, data apa yang terlibat
  dan yang TIDAK, banner/event yang diperpanjang atau dibatalkan,
  kompensasi dan cara klaimnya, langkah yang perlu pemain lakukan.
  Klaim "data aman" tanpa bukti, diam berhari-hari, atau banner hangus
  diam-diam selama downtime = GAGAL. Sesudah pulih: catatan pasca-insiden
  singkat + verifikasi integritas data pemain sebelum layanan dibuka.
  Sumber: https://ascii.jp/en/elem/000/004/459/4459882/
  http://codexzubair.com/blog/incident-response-indie-developers.html
- 245. Identitas PWA stabil (scan 18 Des 2026): manifest `id` ditulis
  sekali dan tidak pernah berubah (mengubah start_url tanpa id mengubah
  identitas app terpasang), ikon `any` dan `maskable` terpisah dan
  teruji tidak kepotong lingkaran/squircle Android, pintasan tekan-lama
  (quest/summon/arena/guild) membuka layar yang dijanjikan namanya,
  badge ikon hanya menyala bila benar ada yang bisa diklaim dan padam
  seketika sesudah klaim (gerbang 39), prompt install hanya sesudah
  pemain melihat nilai game dan bisa ditolak permanen, iOS diberi
  instruksi Add to Home Screen yang benar. Ikon monogram default,
  pintasan nyasar, atau badge bohong = GAGAL. Sumber:
  https://www.mertozen.com/en/blog/pwa-kurulabilir-web-app-manifest-install-badging
  https://docs.pwa.web.id/en/guides/pwa-on-ios
- 246. Kotak putih aset hilang (scan 18 Des 2026 16:51 WIB): slot
  ikon/figur/panel yang asetnya null/gagal tidak boleh tampil sebagai
  kotak putih atau default polos di layar mana pun — placeholder blend
  seukuran (gerbang 108) atau slot disembunyikan dengan alasan.
  Audit: screenshot semua layar dicari persegi putih polos, dan manifest
  aset dicek tidak ada referensi null yang lolos ke build. Satu kotak
  putih terlihat pemain = GAGAL. Sumber:
  https://www.claudepluginhub.com/skills/data-oriented-design-for-games-unity-data-oriented-design-skills/unity-ui-ux-checklist
- 247. Aspek ikon/figur tidak melar (scan 18 Des 2026): layout fleksibel
  (grid bag, bar tombol, kartu hero) tidak boleh mengubah rasio aspek
  ikon, badge, dan figur — ikon lingkaran tetap lingkaran, figur tidak
  gepeng/melebar saat container berubah lebar. Diuji di lebar container
  tersempit dan terlebar yang didukung; melar yang terlihat mata =
  GAGAL walau semua elemen "muat". Sumber:
  https://www.claudepluginhub.com/skills/data-oriented-design-for-games-unity-data-oriented-design-skills/unity-ui-ux-checklist
- 248. Split-screen/multi-window/foldable (scan 18 Des 2026): jendela
  game yang menyempit mendadak (split-screen, multi-window, foldable
  dibuka/ditutup, PiP) tidak menghilangkan state battle, posisi scroll
  daftar, teks yang sedang diketik, dan pilihan pemain; layout menyesuaikan
  tanpa elemen kepotong atau tombol bertumpuk. Melengkapi gerbang
  33/102. Sumber:
  https://quality-assurance.cc/en/blog/layout-testing-different-screens-09-07/
- 249. HUD clamp layar ultrawide (scan 18 Des 2026): di rasio lebih lebar
  dari 16:9 (21:9 ke atas), HUD penting terjangkar di kotak aman tengah
  dan tidak menyebar ke tepi ekstrem sampai tidak terjangkau jempol;
  background boleh memenuhi layar, sprite/figur tidak melar dan tidak
  kepotong tepi. Melengkapi gerbang 33/49. Sumber:
  https://skillmd.com/skills/thanhnguyxnorg/pixelcraft-game-ui
- 250. Hadiah terasa, bukan cuma angka (scan 18 Des 2026): klaim
  hadiah/quest/summon punya konfirmasi visual bergerak + suara yang
  sesuai nilai hadiah (bukan diam-diam angka berubah), dan animasi
  count-up angka berhenti tepat di nilai akhir sebenarnya — tidak
  melewati, tidak kurang, dan bisa dilewati tap tanpa mengubah hasil
  (klaim tetap idempoten, gerbang 95). Hadiah besar yang terasa sama
  seperti hadiah kecil, atau count-up berbohong = GAGAL. Sumber:
  https://toziagency.com/blog/mobile-game-ui-art-checklist/
- 251. Event kedaluwarsa saat layar terbuka (scan 18 Des 2026 17:51
  WIB): countdown event/banner/shop yang mencapai nol saat pemain
  sedang di layarnya tidak membekukan UI, tidak menelan klaim/pull
  yang sudah sah sebelum nol, dan transisi ke keadaan tutup tampil
  jelas (tombol nonaktif beralasan, bukan hilang diam-diam). Diuji
  dengan jam dimajukan melewati batas saat layar terbuka.
- 252. Drag-scroll bukan tap (scan 18 Des 2026): menggeser daftar,
  grid bag, atau bar scroll lalu melepas jari tidak memicu klik item/
  tombol di bawah titik lepas; tap yang sah tetap responsif tanpa
  jeda. Diuji scroll cepat dan scroll pelan di semua daftar.
- 253. Fokus keyboard terlihat (scan 18 Des 2026): di browser desktop,
  urutan Tab mengikuti urutan visual, cincin fokus terlihat jelas di
  tombol/kartu/tab, dan Enter/Space menjalankan aksi yang sama dengan
  tap. Elemen interaktif yang tidak terjangkau keyboard = GAGAL.
- 254. Aset tanpa pop-in/flash (scan 18 Des 2026): figur, ikon, dan
  background tidak berkedip putih, tidak muncul terlambat sesudah
  layout tampil, dan tidak berganti resolusi kasar→halus di depan
  pemain; aset layar berikutnya di-preload/decode sebelum tampil.
  Melengkapi gerbang 57/184/246.
- 255. Tumpukan modal + Back (scan 18 Des 2026): tombol Back Android/
  Escape menutup hanya modal/panel teratas dan mengembalikan fokus ke
  pemicunya; tidak keluar dari game, tidak menutup semua modal
  sekaligus, dan tidak meninggalkan overlay tak terlihat yang memblokir
  tap (gerbang 95).
- 256. Drag batal aman + snap slot (scan 18 Des 2026 18:51 WIB,
  RuneScape Mobile): menyeret equip/item ke slot tujuan memakai snap
  ke slot sah terdekat dalam toleransi jari; melepas di luar slot sah
  mengembalikan item ke asal persis — tidak hilang, tidak duplikat,
  tidak tertukar diam-diam. Melengkapi gerbang 223/225. Sumber:
  https://dev.to/oceanviewgames/mobile-ui-design-for-complex-games-lessons-from-runescape-mobile-2928
- 257. Timer mode jujur (scan 18 Des 2026, Blue Archive Joint Firing
  Drill): timer time-attack/score-attack mulai hanya sesudah loading
  selesai dan kontrol di tangan pemain, berhenti saat modal sistem,
  loading, atau aplikasi ke latar; sweep memakai skor tercatat apa
  adanya, bukan dihitung ulang acak. Pemain HP lambat tidak dihukum
  waktu loading. Sumber: https://bluearchive.wiki/wiki/Joint_Firing_Drill
- 258. Tiket menumpuk tampil cap-nya (scan 18 Des 2026, Blue Archive):
  tiket/attempt harian yang carry-over menampilkan jumlah, cap simpan,
  dan jam reset di layar mode; tiket yang hangus karena cap dinyatakan
  sebelum hangus, tidak hilang diam-diam. Sumber:
  https://bluearchive.wiki/wiki/Joint_Firing_Drill
- 259. Kupon kosmetik jujur (scan 18 Des 2026, Reverse: 1999 4.0):
  kupon tukar skin/background menampilkan pool lengkap dan masa
  berlaku sebelum dibeli/ditukar; skin yang sudah dimiliki tidak bisa
  ditukar dobel, dan perubahan pool tidak mengurangi nilai kupon yang
  sudah dipegang pemain. Sumber:
  https://ikawogi.com/en/news/update-reverse-1999-version-4-0-2026-12
- 260. Penempatan petak terbaca (scan 18 Des 2026, HSR 4.8 Bangboo
  board): mode papan/petak menampilkan preview jangkauan dan petak
  sah sebelum konfirmasi, batal penempatan tanpa biaya, dan unit
  terpasang tidak menutupi jalur musuh, musuh, atau petak kosong
  sampai tidak terbaca di HP. Sumber:
  https://opera.sportskeeda.com/esports/hsr-4-8-livestream-summary-release-date-banners-redeem-codes-everything-new-honkai-star-rail
- 261. Refund konfigurasi ulang hero utuh (scan 18 Des 2026 19:51
  WIB, Etheria: Restart Animus Reconfigure): reset level/bintang/
  talent hero menampilkan daftar refund material per item persis
  sebelum konfirmasi, refund masuk bag utuh dan atomik (tidak
  sebagian), hero di formasi/arena/guild terkunci dengan label
  alasan, dan sisa jatah gratis/biaya berikutnya tampil sebelum
  dipakai. Refund kurang satu item saja = GAGAL. Sumber:
  https://www.gameleap.com/articles/etheria-restart-patch-note-ss7-1
- 262. Adegan tanggal susulan (scan 18 Des 2026, Granblue Fantasy):
  adegan ulang tahun/login musim/dialog satu hari yang terlewat
  karena gangguan atau absen bisa dibuka dalam jendela susulan yang
  dinyatakan (mis. 7 hari) dengan label susulan; menonton susulan
  tidak memberi hadiah dobel dan tidak mengunci adegan tahun
  berikutnya. Sumber: https://nipanipa.com/news/2243499?page=3
- 263. Tahan-untuk-konfirmasi belanja besar (scan 18 Des 2026,
  aksesibilitas game): pembelian di atas ambang diamond wajib tahan
  tombol dengan cincin/bar progres terlihat; melepas jari sebelum
  penuh membatalkan tanpa biaya, dan sesudah penuh transaksi terjadi
  tepat sekali. Tap biasa tidak pernah menyelesaikan belanja besar.
  Sumber: https://cobomakesgames.com/blog/accessibility-settings-in-games/
- 264. Suksesi guild teraudit (scan 18 Des 2026): klaim kepemimpinan
  guild sesudah pemimpin absen melewati ambang yang dinyatakan
  menampilkan syarat, sisa waktu, dan catatan audit yang terlihat
  semua anggota; undangan guild tidak hilang diam-diam dan mode
  gabung (terbuka/permintaan/undangan) tampil sebelum pemain
  bergabung. Sumber:
  https://mebulalegends.bitmeup.com/wiki/en/guide/guild/
- 265. Pengecualian voucher dinyatakan di muka (scan 18 Des 2026,
  Arknights kolaborasi): skin/item yang tidak bisa dibeli dengan
  kupon/voucher kosmetik yang berlaku umum dinyatakan di kartu item
  sebelum pemain membeli kuponnya, bukan baru ketahuan di layar
  tukar. Melengkapi gerbang 259. Sumber:
  https://gamingonphone.com/news/arknights-my-little-pony-collaboration-details/
- 266. Restore pembelian + refund entitlement (scan 18 Des 2026
  20:51 WIB): pembelian diamond/skin/background yang terputus crash/
  koneksi sesudah konfirmasi store tetap terkirim tepat sekali;
  tombol pulihkan pembelian mengembalikan entitlement yang sah di
  perangkat/akun yang sama, dan refund/pembatalan pembayaran
  mencabut itemnya dengan pemberitahuan jelas — tidak ada item
  gratis tertinggal, tidak ada pembelian sah yang hilang diam-diam.
  Sumber:
  https://testers-hub.com/mobile-game-testing-before-launch/
  https://quality-assurance.cc/en/blog/cloud-save-mobile-game-testing-checklist/
- 267. Syarat perangkat minimum dinyatakan (scan 18 Des 2026, Nikke
  Desember 2026): kebutuhan storage bebas dan versi OS minimum
  tampil sebelum unduh/update, dan pemain yang perangkatnya akan
  terkunci oleh syarat baru diperingatkan di dalam game sebelum
  update wajib — bukan ketahuan saat tidak bisa login. Sumber:
  https://www.kakao.gg/en/games/nikke/nikke-december-3-update-christmas-banners-and-21-day-login-rewards
- 268. Teks tooltip/deskripsi cocok data (scan 18 Des 2026, Brown
  Dust 2 17 Des): tooltip step-up, deskripsi banner, dan teks
  bantuan wajib sama isinya dengan data asli (rate, isi pool,
  harga, syarat) di portrait DAN landscape; teks salah yang lolos
  rilis = GAGAL walau mekaniknya benar, dan koreksinya diumumkan
  di papan masalah diketahui. Sumber:
  https://www.browndust2.wiki/updates/events/
- 269. Pecah stack tepat + bag virtualised stabil (scan 18 Des
  2026, KERAMOS UI kit): memecah stack item menghasilkan jumlah
  persis yang dipilih (tidak lebih/kurang, total sebelum=sesudah),
  dan grid bag besar yang dirender virtual tidak menampilkan
  sel kosong/kedip saat scroll cepat, posisi scroll bertahan
  sesudah equip/filter. Melengkapi gerbang 72. Sumber:
  https://forums.unrealengine.com/t/nexa-visuals-keramos-aegean-rpg-ui-kit-world-map/2877461
- 270. Sanksi ranking manipulasi teraudit (scan 18 Des 2026, Brown
  Dust 2): hasil battle/arena yang terbukti dimanipulasi dihapus
  dari ranking dan aula kehormatan dengan catatan audit yang bisa
  dilihat (siapa, musim apa, alasan kategori), hadiah musim yang
  sudah terlanjur diberikan dicabut atau dinyatakan tidak bisa
  dicabut — ranking tidak pernah diam-diam berubah tanpa jejak.
  Sumber: https://browndust2meta.com/news/
- 271. Hit-test grid tombol tertutup (scan 18 Des 2026 21:51 WIB,
  Specter UI Sweep): tiap tombol diuji grid titik di seluruh areanya
  seperti tap asli — tombol yang sebagian besar tertutup panel/figur/
  badge lain terdeteksi dan disebut namanya, bukan hanya overlap
  bounding box (gerbang 28). Badge kecil di sudut bukan kegagalan;
  area tengah tombol tertutup = GAGAL. Sumber:
  https://www.spectertest.dev/docs/advanced/ui-sweep
- 272. Foot-slide interval stance (scan 18 Des 2026): kaki yang
  menapak wajib diam di ruang dunia selama seluruh interval stance,
  bukan hanya cocok di frame kontak pertama/terakhir — drift di
  tengah interval dan saat akselerasi/berhenti tetap skating.
  Diuji overlay posisi kaki menapak di ruang dunia pada video gerak
  figur (jalan/dash/lobby), kecepatan gerak = stride ÷ durasi loop.
  Sumber: https://www.framesprite.com/guides/fix-sprite-animation-foot-sliding
  https://dev.to/_9848c5582063b42abecb7/why-a-clean-sprite-loop-can-still-slide-debugging-feet-across-three-coordinate-spaces-114c
- 273. Siluet pose kunci animasi (scan 18 Des 2026): pose kunci tiap
  animasi figur (antisipasi, ekstrem, kontak, recoil, settle)
  diperkecil jadi thumbnail siluet hitam — aksi terbaca dari siluet
  saja dari kamera game, tanpa twinning (anggota kiri-kanan cermin),
  pusat gravitasi di atas tumpuan pada pose diam/lambat. Siluet
  tidak terbaca = animasi tidak akan terbaca = GAGAL. Sumber:
  https://skillmd.com/skills/anthonyhanba-boop/animation-principles
- 274. Audit layout-bounds overlay (scan 18 Des 2026): screenshot
  gate layar kunci juga diambil dengan overlay batas layout menyala
  (outline tiap elemen) — overlap, clipping tepi layar, dan elemen
  keluar safe-area terlihat seketika, bukan ditebak dari screenshot
  bersih. Temuan overlay yang tidak terlihat di screenshot bersih
  tetap GAGAL sampai dijelaskan. Sumber:
  https://trendifymagazine.com/a-practical-guide-to-finding-and-fixing-mobile-ui-issues/
- 275. Anggaran overdraw (scan 18 Des 2026): lobby dan battle
  diperiksa debug view overdraw — area yang digambar berlapis-lapis
  (panel transparan di atas figur di atas efek) dibatasi; overdraw
  berat di HP kentang = frame patah walau screenshot diam bagus.
  Melengkapi gerbang 53/101. Sumber:
  https://trendifymagazine.com/a-practical-guide-to-finding-and-fixing-mobile-ui-issues/
- 276. Regresi screenshot deterministik (scan 18 Des 2026 22:51
  WIB): layar kunci ditangkap dengan animasi/tween/partikel
  dibekukan di frame tetap, RNG UI di-seed, dan data pemain tetap
  (nama, balance, tanggal) lewat jalur debug/deep-link — matriks
  resolusi/aspect (termasuk 19,5:9 dan tablet), safe area notch
  on/off, bahasa terpanjang, dan skala UI terbesar. Tangkapan
  yang tidak bisa direproduksi persis tidak sah sebagai bukti
  gate. Sumber:
  https://dev.to/juegostudiosofficial/automating-screenshot-regression-tests-for-game-ui-a-small-team-setup-263d
- 277. Pseudo-lokalisasi +30–40% (scan 18 Des 2026): semua string
  dipanjangkan 30–40% dengan penanda dan karakter beraksen,
  dirender font shipping + fallback di HP terkecil yang didukung
  — label terpotong, tombol tetap-tinggi yang pecah, atau chip
  HUD terdorong ke notch/gesture bar = GAGAL, ketahuan sebelum
  penerjemah melihat teks. Melengkapi gerbang 35. Sumber:
  https://dev.to/juegostudiosofficial/automating-screenshot-regression-tests-for-game-ui-a-small-team-setup-263d
  https://bugnet.io/blog/how-to-catch-ui-bugs-before-release
- 278. Fixture string terpanjang (scan 18 Des 2026): field dinamis
  (nama pemain, hero, item, guild) diuji dengan panjang maksimum
  yang diizinkan di tiap layar yang menampilkannya — lobby,
  kartu, bag, guild, arena, hasil battle — bukan nama pendek
  contoh. Overflow/ellipsis pada aksi utama = GAGAL. Sumber:
  https://dev.to/juegostudiosofficial/automating-screenshot-regression-tests-for-game-ui-a-small-team-setup-263d
- 279. Diff bertoleransi + triptych bukti (scan 18 Des 2026):
  perbandingan screenshot memakai ambang per-kanal/perseptual
  dan persen area berubah (awal 0,1–0,5%), bukan piksel persis;
  tiap kegagalan menyimpan tiga gambar — referensi, tangkapan
  baru, diff berhighlight. Ikon yang kehilangan sprite sesudah
  ganti atlas dan tombol terdorong keluar layar ketahuan dari
  diff ini walau screenshot bersih terlihat "baik-baik saja".
  Sumber:
  https://dev.to/juegostudiosofficial/automating-screenshot-regression-tests-for-game-ui-a-small-team-setup-263d
- 280. Smoke subset tiap build, matriks penuh sebelum deploy
  (scan 18 Des 2026): 5–10 layar risiko tertinggi (title,
  tutorial, lobby, summon, battle, bag, shop) satu resolusi
  dicek regresinya tiap build/preview; matriks penuh gerbang
  276 wajib sebelum deploy. Lolos smoke tapi gagal matriks =
  GAGAL deploy. Sumber:
  https://dev.to/juegostudiosofficial/automating-screenshot-regression-tests-for-game-ui-a-small-team-setup-263d
- 281. Efek eliminasi/kosmetik battle (scan 18 Des 2026 23:51 WIB):
  efek tumbang musuh/ultimate kosmetik tidak boleh menutupi angka
  damage, HP musuh berikutnya, drop, atau tombol; durasi pendek,
  ada opsi matikan, dan saat repeat/auto efek ringkas otomatis.
  Efek yang menghalangi baca battle = GAGAL. Sumber:
  https://critdaily.com/news/epic-seven-8-8-episode-6-finale-ashen-apocalypse-aether-element
- 282. Angka peluang summon sinkron (scan 18 Des 2026): perencana/
  kalkulator pity di game wajib memakai rate dan aturan pity yang
  sama persis dengan summon asli; diuji terhadap tabel rate resmi
  untuk pity awal, tengah, dan jaminan. Angka peluang yang beda
  dari mesin summon = GAGAL. Sumber:
  https://10015.io/tools/gacha-simulator
- 283. Sumber buff global terbaca (scan 18 Des 2026): buff pasif
  akun/board yang berlaku ke semua hero wajib tampil sumbernya di
  layar stat/battle (ikon + nilai per sumber), supaya CP dan angka
  damage bisa dijelaskan pemain. Buff tak terlihat asal-usulnya =
  GAGAL. Sumber:
  https://gamemarket.gg/news/epic-seven/what-is-in-the-latest-epic-seven-update-patch-notes-explained
- 284. Stack tampil x/cap (scan 18 Des 2026): status bertumpuk
  (racun/bakar/pendarahan/poin archetype) wajib menampilkan jumlah
  sekarang dan batasnya, termasuk saat cap dinaikkan hero lain;
  ikon stack tanpa angka/cap = GAGAL. Sumber:
  https://theapkbox.com/news/reverse-1999-version-4-0-launches-december-17-2026-with-new-characters-and-rewards
- 285. Drift komponen antar layar (scan 19 Des 2026 00:51 WIB):
  komponen yang sama (tombol, panel, tab, kartu) wajib memakai token
  desain yang sama di semua layar; update design system yang hanya
  masuk sebagian layar sehingga tombol yang sama tampil beda antar
  menu = GAGAL. Audit screenshot komponen sama berdampingan dari
  layar berbeda, bukan satu layar saja. Sumber:
  https://www.drizz.dev/post/hud-menu-shop-regression-mobile-games
- 286. Ujung scroll daftar (scan 19 Des 2026): item/slot terakhir
  daftar panjang (bag, roster, quest, shop) bisa dicapai dan terlihat
  penuh; daftar tidak scroll melewati item terakhir menjadi ruang
  kosong, dan slot equip/aksi terakhir tidak terpotong di bawah
  viewport. Diuji scroll sampai mentok di kedua orientasi. Sumber:
  https://www.drizz.dev/post/hud-menu-shop-regression-mobile-games
- 287. Overflow saldo HUD (scan 19 Des 2026): saldo yang melewati
  cadangan digit top bar (mis. >99.999) tidak mendorong ikon/tombol
  tetangga keluar safe area atau menimpa elemen lain; singkatan K/M
  konsisten di ambang yang sama (melengkapi gerbang 77). Diuji saldo
  0, 99.999, dan sangat besar di layar tersempit. Sumber:
  https://www.drizz.dev/post/hud-menu-shop-regression-mobile-games
- 288. Pratinjau aksesibilitas elemen asli (scan 19 Des 2026):
  setting ukuran teks, kontras/palet, dan kurangi flash menampilkan
  contoh elemen asli (penanda battle, badge rarity, HUD) dan berlaku
  seketika saat dipilih, bukan label/toggle saja; pemain melihat
  akibatnya sebelum keluar Settings. Sumber:
  https://gameportalscript.com/blog/html5-colorblind-friendly-modes
- 289. Sinkron tema semantik DOM-canvas (scan 19 Des 2026): peran
  warna yang sama (rarity, elemen, bahaya, sukses, terpilih) berubah
  bersamaan di menu DOM dan battle canvas saat tema/palet
  aksesibilitas diganti; ikon, partikel, dan overlay tidak tertinggal
  warna lama. Satu peran = satu token di kedua permukaan. Sumber:
  https://gameportalscript.com/blog/html5-colorblind-friendly-modes
290. Fokus pulih sesudah sort/filter/equip (scan 19 Des 2026 01:51 WIB):
    sesudah sortir, filter, pasang equip, atau klaim, fokus/pilihan
    kembali ke item yang sama (atau tetangga terdekat bila item hilang
    dari daftar) dan posisi scroll bertahan — pemain tidak dilempar ke
    atas daftar dan tidak kehilangan tempatnya. Diuji di bag/roster/
    quest dengan item terpilih di tengah daftar panjang. Sumber:
    https://uipeeps.com/resources/inventory-ui-wireframe
291. Label yatim dasar scroll (scan 19 Des 2026): judul seksi/label
    kelompok tidak tertinggal sendirian di dasar viewport dengan isinya
    di bawah lipatan; label dan minimal satu baris isinya tampil
    bersama, atau label ikut scroll. Sumber:
    https://lobehub.com/skills/krzemienski-validationforge-visual-inspection
292. Baseline sejajar satu baris (scan 19 Des 2026): teks yang satu
    baris (nama + level, harga + ikon mata uang, label + nilai) duduk
    di baseline yang sama; ikon sejajar optik dengan teksnya, bukan
    melayang di atas/bawah. Diukur di screenshot, bukan dikira. Sumber:
    https://skillmd.com/skills/dimmkirr/visual-qa
293. Ruang mati bawah (scan 19 Des 2026): tidak ada pita kosong besar
    tanpa fungsi di bawah konten (bottom-heavy dead space) sementara
    konten menempel atas; distribusi vertikal disengaja di kedua
    orientasi dan rasio ekstrem. Sumber:
    https://skillmd.com/skills/dimmkirr/visual-qa
294. Metrik font OEM/fallback (scan 19 Des 2026): layout diuji dengan
    font sistem OEM dan fallback yang metriknya beda dari font utama —
    label tidak terpotong, tombol tidak pecah, baris tidak bergeser
    hanya karena HP memakai font bawaan pabrik. Sumber:
    https://trendifymagazine.com/a-practical-guide-to-finding-and-fixing-mobile-ui-issues/
295. Pulih sesudah backgrounding (scan 19 Des 2026 02:51 WIB): sesudah
    aplikasi/browser di-background lalu kembali, layar yang sama tampil
    dengan posisi scroll, modal, dan pilihan yang sama; tidak reset ke
    lobby dan tidak ada layout shift/clip sesaat. Diuji di bag, quest,
    dan tengah battle. Sumber:
    https://www.drizz.dev/post/hud-menu-shop-regression-mobile-games
296. Lapisan safe-area terpisah (scan 19 Des 2026): background, dim, dan
    efek full-screen mengisi seluruh layar termasuk bawah notch;
    hanya HUD/tombol/teks terbaca yang masuk safe area. Background yang
    ikut terpotong safe area menyisakan pita kosong = GAGAL. Sumber:
    https://dev.to/hano/5-reasons-your-unity-mobile-ui-breaks-across-devices-5a94
297. String terpanjang dinamis (scan 19 Des 2026): label yang diisi data
    (nama hero/item/guild/pemain, judul quest, pesan error) diuji dengan
    string terpanjang yang mungkin, bukan contoh pendek; tidak overflow,
    tidak menimpa ikon, ellipsis hanya dengan cara melihat teks penuh.
    Sumber:
    https://www.claudepluginhub.com/skills/data-oriented-design-for-games-unity-data-oriented-design-skills/unity-ui-ux-checklist
298. Popup lentur (scan 19 Des 2026): popup punya tinggi maksimum dan
    scroll internal untuk isi panjang; judul + tombol aksi tetap terlihat,
    popup tidak keluar viewport di layar pendek/landscape. Sumber:
    https://dev.to/hano/5-reasons-your-unity-mobile-ui-breaks-across-devices-5a94
299. Rotasi/resize menjaga state (scan 19 Des 2026): rotasi perangkat,
    resize jendela, atau fold/unfold tidak menghilangkan teks terketik,
    posisi daftar, dan layar terbuka; orientasi terkunci tetap terkunci
    di semua layar termasuk webview. Sumber:
    https://quality-assurance.cc/en/blog/layout-testing-different-screens-09-07/
300. Audit momen koinsidensi (scan 19 Des 2026 03:51 WIB): QC diorganisasi
    per momen, bukan per layar — tiap pasangan pemberitahuan yang bisa
    tampil di frame yang sama (toast + banner, popup damage + peringatan,
    countdown + modal) dipaksa tampil bersamaan dan di-screenshot; dua
    pesan benar yang mendarat di baris yang sama = GAGAL. Sumber:
    https://skillmd.com/skills/abagames/auditing-game-screen-readability
301. Manifest rect + draw order mekanis (scan 19 Des 2026): game melaporkan
    rect dan urutan gambar tiap teks/indikator/panel HUD dari data renderer
    yang sama (bukan daftar tangan) untuk frame yang ditangkap; cek mekanis
    overlap, occluded (tertutup panel opak yang digambar sesudahnya),
    offscreen, glyph terlalu kecil, kontras terlalu redup, dan teks sesaat
    terlalu singkat. Skrip cek wajib --self-test melaporkan semua kelas
    cacat sebelum dipakai; tanpa manifest, hasil dilabeli inspected bukan
    checked. Sumber sama gerbang 300.
302. Teks sesaat cukup lama dibaca (scan 19 Des 2026): durasi tampil toast/
    banner/popup sebanding panjang teksnya di ukuran HP; pesan yang hilang
    sebelum sempat dibaca, atau antrean toast yang menelan pesan penting,
    = GAGAL. Melengkapi gerbang 73. Sumber sama gerbang 300.
303. Elemen menempel dunia di tepi (scan 19 Des 2026): elemen yang menempel
    figur/dunia (nama, bar HP, ikon status, angka damage) diuji di tiap tepi
    layar dan di bawah tiap panel HUD — tidak terpotong tepi, tidak tertutup
    panel, tidak melompat saat figur di pinggir arena. Sumber sama 300.
304. Keyboard HP tidak menutup aksi (scan 19 Des 2026): form nama pemain/
    guild/pencarian diuji dengan keyboard HP asli terbuka — tombol aksi
    utama dan field yang sedang diisi tetap terlihat dan bisa diketuk,
    layout tidak lompat saat keyboard tutup. Sumber:
    https://juliapottinger.com/resources/visual-qa-checklist/
305. Bukti QC segar (scan 19 Des 2026 04:51 WIB): tiap screenshot/video
    bukti QC wajib tercatat build/versi, viewport, dan route/layar yang
    diambil; bukti dari build lama, viewport beda dari klaim, atau
    profil browser basi tidak sah sebagai bukti LOLOS. Laporan QC yang
    tidak bisa menunjukkan bukti segar = BELUM-LOLOS. Sumber:
    https://skillmd.com/skills/purichw/mobile-web-qa
306. Pause sejati battle (scan 19 Des 2026): pause menghentikan semua
    yang berjalan — timer buff/debuff, animasi/niat musuh, cutscene,
    regen energy — bukan hanya input pemain; resume tidak melompatkan
    state seolah waktu tetap jalan. Diuji pause tengah ultimate dan
    tengah giliran musuh. Sumber:
    https://datafield.dev/video-game-design/appendices/appendix-i-accessibility-checklist.html
307. Skala teks minimum (scan 19 Des 2026): selain skala terbesar
    (gerbang 35), layout diuji di skala font terkecil yang didukung —
    tombol/baris tidak renggang pecah, gap tidak menelan hierarki,
    target sentuh tetap >=48dp walau teks mengecil. Sumber:
    https://quality-assurance.cc/en/blog/layout-testing-different-screens-09-07/
308. Info suara punya padanan visual (scan 19 Des 2026): cue audio
    penting di luar dialog (ultimate siap, peringatan boss, klaim
    tersedia, giliran pemain) wajib punya ikon/teks padanan sehingga
    main bisu tetap paham; sebaliknya peringatan visual penting punya
    cue suara opsional. Melengkapi subtitle dialog gerbang 197. Sumber:
    https://fantasyglassui.com/accessibility/
    https://datafield.dev/video-game-design/appendices/appendix-i-accessibility-checklist.html
309. Satu klik Layar Tenang (scan 19 Des 2026): satu preset
    aksesibilitas sekali tap mematikan bersamaan camera shake, flash,
    parallax lobby, dan pulsasi UI; mematikannya memulihkan setting
    pemain sebelumnya persis, bukan reset ke default. Diuji video
    ultimate + lobby sebelum/sesudah. Melengkapi gerbang 41/55. Sumber:
    https://fantasyglassui.com/accessibility/
310. Anggaran hitstop/shake per bobot aksi (scan 19 Des 2026 05:51 WIB):
    hit ringan hitstop 35–60ms + shake 80ms amplitudo kecil, crit/break
    85–120ms, boss/killing blow 150–200ms; shake trauma-based (kuadrat,
    decay halus, noise mulus bukan random per frame), flash target 1–4
    frame. HUD/bar HP/tombol TIDAK ikut shake — hanya dunia/kamera.
    Shake sama besar untuk semua hit, atau HUD ikut bergoyang = GAGAL.
    Melengkapi gerbang 41/55/101. Sumber:
    https://dev.to/knowhystudio/why-pixel-art-vfx-sprite-sheets-break-in-godot-4-phaser-3-and-how-to-validate-them-before-odo
    https://comfyengine.org/blog/screen-shake-and-game-feel/
311. Kontrak timing animasi + event track (scan 19 Des 2026): tiap skill/
    ultimate punya angka startup/active/recovery/cancel window sebelum
    aset dibuat; SFX, VFX, shake, dan momen damage menempel sebagai
    event bernama di frame klip, bukan timer hardcode di kode — re-time
    animasi tidak boleh mendesinkronkan suara/efek. Damage muncul
    sebelum/sesudah frame kontak visual = GAGAL. Sumber:
    https://gamedesignerx.com/blog/startup-active-recovery-an-animation-spec-your-team-can-build-against
312. Sheet sprite habis dibagi (scan 19 Des 2026): lebar/tinggi sheet
    habis dibagi ukuran sel (sisa 0), padding transparan ≥1px di luar
    piksel menyala terluar untuk sprite berputar, filtering sesuai jenis
    aset dinyatakan eksplisit. Sheet 510px untuk sel 64px yang membocorkan
    1px frame tetangga saat kamera subpixel = GAGAL. Melengkapi 65/68.
    Sumber sama gerbang 310.
313. Integritas ranking arena (scan 19 Des 2026, BD2 17 Des: 31 akun
    disanksi, catatan ranking dihapus): hasil arena/guild raid diaudit
    terhadap replay/state yang masuk akal; skor mustahil (damage di luar
    batas kit, waktu mustahil) tidak tampil di papan, dan pembersihan
    diumumkan ringkas tanpa membuka data pribadi. Papan yang memajang
    skor hasil manipulasi = GAGAL kepercayaan. Sumber:
    https://browndust2meta.com/news/
314. Feedback aksi berskala bobot (scan 19 Des 2026): setiap aksi pemain
    dijawab seketika di tiga kanal — terlihat, terdengar, bergerak —
    diskalakan bobotnya (tap ringan vs ultimate vs klaim besar beda
    shake/freeze/partikel/suara). Aksi tanpa jawaban sampai layar
    berganti, atau semua aksi terasa sama beratnya, = GAGAL.
    Melengkapi gerbang 52/63. Sumber:
    https://www.claudepluginhub.com/skills/xyloforge-game-skills/game-detail-bar
315. Uji jangkauan klik grid titik (scan 19 Des 2026 06:51 WIB): tiap
    kontrol diuji hit-test grid titik di seluruh permukaannya seperti
    klik asli — kontrol yang sebagian besar tertutup elemen lain
    (badge sudut kecil tidak dihitung) = GAGAL, walau screenshot
    terlihat baik. Sumber: https://www.spectertest.dev/docs/advanced/ui-sweep
316. Audit sesudah animasi settle (scan 19 Des 2026): audit
    overlap/tepotong/off-screen dijalankan sesudah animasi masuk
    layar selesai (settle), dan juga sekali di tengah animasi untuk
    memastikan tidak ada kedipan elemen salah tempat; audit hanya di
    frame pertama = bukti tidak sah. Sumber sama gerbang 315.
317. String terpanjang per jenis layar (scan 19 Des 2026): nama item
    shop terpanjang, deskripsi misi terpanjang, pesan error
    terpanjang, dan label setting terpanjang masing-masing diuji di
    layar tersempit — bukan hanya label tombol. Teks meluber/
    menimpa ikon/terpotong di salah satu jenis = GAGAL. Melengkapi
    gerbang 35. Sumber:
    https://dev.to/hano/5-reasons-your-unity-mobile-ui-breaks-across-devices-5a94
318. Modal mengembalikan keadaan pemanggil (scan 19 Des 2026): tutup
    modal/toast/popup mengembalikan fokus, posisi scroll, dan pilihan
    layar pemanggil persis seperti sebelum modal dibuka; modal tampil
    di atas induk yang benar, bukan induk basi sesudah ganti layar.
    Sumber: https://www.drizz.dev/post/hud-menu-shop-regression-mobile-games
319. Pengelompokan Gestalt (scan 19 Des 2026 07:51 WIB): label wajib
    paling dekat ke kontrolnya sendiri, elemen terkait berada dalam
    wilayah bersama (panel/grup) yang jelas, tombol fungsi sama tampil
    sama rupa dan tombol destruktif beda sengaja. Label yang secara
    jarak lebih dekat ke tombol tetangga, atau grup yang hanya
    dibedakan warna tipis, = GAGAL. Sumber:
    https://skillmd.com/skills/dimmkirr/visual-qa
320. Batas aksi utama per layar (scan 19 Des 2026): aksi utama yang
    tampil bersamaan di satu layar maks 5–7 dan satu yang paling
    dominan; selebihnya masuk tab/menu. Layar dengan banyak tombol
    sama berat berebut perhatian (Hick's law) = GAGAL, walau semua
    tombol berfungsi. Melengkapi gerbang 30/58. Sumber sama 319.
321. Pratinjau event terkunci jujur (scan 19 Des 2026, Limbus 8.5:
    menu event terbuka sebelum battlenya): layar event yang belum
    terbuka wajib menampilkan syarat buka + tanggal/jam buka dalam
    kata pemain, bukan tombol mati tanpa alasan; yang sudah bisa
    dilihat (hadiah, cerita) dibedakan jelas dari yang masih terkunci.
    Sumber: https://oxogames.gg/en/articles/limbus-company-spring-cultivation-30-day-training/
322. Masa tukar mata uang event (scan 19 Des 2026, Limbus 8.5: toko
    tukar buka berminggu-minggu sesudah event): mata uang event tidak
    hangus diam-diam saat event tutup — toko tukar buka masa tenggang
    dengan countdown terpisah dari countdown event, dan sisa saldo
    sesudah tenggang dikonversi/dijelaskan, bukan hilang. Sumber:
    https://gamersclassified.com/latest-mobile-gaming/limbus-company-10-december-update-spring-cultivation-bokgak-meursault-sinclair-ishmael-extraction/
323. Fokus tidak tertutup lapisan lengket (scan 19 Des 2026, WCAG 2.4.11
    Focus Not Obscured): elemen yang sedang fokus/dipilih tidak boleh
    tertutup sticky header, dock bawah, keyboard HP, toast, atau panel
    banding — termasuk saat scroll daftar panjang dan sesudah sort/
    filter memindahkan item terpilih. Fokus yang ada tapi tidak terlihat
    = GAGAL. Melengkapi gerbang 92/217/318. Sumber:
    https://shahidhussain.dev/blog/mobile-app-accessibility-checklist/
324. Entri berulang dilarang (scan 19 Des 2026, WCAG 3.3.7 Redundant
    Entry): alur tidak meminta informasi yang sama dua kali — nama
    pemain, nama guild, kode formasi/replay yang sudah diisi diisi
    otomatis atau bisa dipilih dari yang sudah ada. Meminta pemain
    mengetik ulang data yang game sudah punya = GAGAL. Sumber sama 323.
325. Tile bag saluran terpisah + filter terlihat (scan 19 Des 2026):
    satu tile item empat pekerjaan dipisah salurannya — siluet =
    identitas, frame = rarity, badge sudut = status (baru/terkunci/
    quest), angka kecil berjangkar = qty; menonaktifkan satu saluran
    (mis. frame rarity) tidak membuat item tidak bisa ditemukan.
    Filter aktif tampil sebagai chip dengan jumlah hasil + tombol
    hapus-semua, dan panel banding yang dipin tidak menutupi tile
    yang sedang fokus. Tile yang jadi tumpukan glow/badge/angka sama
    berat = GAGAL. Melengkapi gerbang 66. Sumber:
    https://www.nezhaseo.com/article/cv4zvaced659fdff7ab4d28e2b3de.html
    http://review-p5zg.nezhaseo.com/article/u1jor7v7.html
326. Ambang fase boss lintas jenis damage (scan 19 Des 2026, Limbus
    10 Des: battle macet karena ambang HP pola boss terlewati damage
    Bleed tanpa memicu Stagger): melewati ambang HP fase/stagger boss
    wajib memicu transisi apa pun sumber damagenya — skill, racun/
    bakar/pendarahan, fixed damage, reflected, overkill yang melewati
    dua ambang sekaligus. Diuji per jenis damage tepat di ambang dan
    melewati ambang; battle yang tidak bisa lanjut karena transisi
    terlewat = GAGAL. Melengkapi gerbang 200. Sumber:
    https://store.steampowered.com/news/app/1973530/view/690902472124792934
327. Bantuan konsisten (scan 19 Des 2026 10:51 WIB, WCAG 3.2.6):
    tombol bantuan/panduan yang muncul di banyak layar wajib di posisi
    relatif yang sama dan ikon/label sama; bantuan yang berpindah
    tempat antar layar = GAGAL. Sumber:
    https://uiuxpass.com/guides/wcag-22-checklist-designers.html
328. Konten hover/fokus bisa ditutup (scan 19 Des 2026, WCAG 1.4.13):
    tooltip/popover yang muncul karena hover/fokus wajib bisa ditutup
    tanpa memindahkan fokus, bisa di-hover sendiri, dan tetap tampil
    sampai pemain menutup/memindahkan fokus — tidak hilang saat jari/
    kursor bergerak ke arahnya. Tooltip yang kabur saat mau dibaca =
    GAGAL. Sumber sama gerbang 327.
329. Pause gerak otomatis (scan 19 Des 2026, WCAG 2.2.2): gerak
    otomatis yang berjalan >5 detik berdampingan konten lain
    (parallax lobby, carousel banner, animasi latar) wajib punya
    kontrol pause/stop/sembunyi yang terlihat, kecuali gerak itu
    memang esensial. Melengkapi gerbang 55 (kurangi gerak di setting)
    dengan kontrol di tempat. Sumber sama gerbang 327.
330. Reflow 320px + zoom teks 200% (scan 19 Des 2026, WCAG 1.4.10):
    layar kunci diuji di lebar setara 320 CSS px dan zoom teks 200%
    tanpa scroll dua arah untuk tugas utama dan tanpa teks/aksi
    terpotong atau tumpang tindih; pengecualian hanya konten yang
    memang butuh dua dimensi (peta/grid besar) dan dinyatakan.
    Melengkapi gerbang 35/51. Sumber:
    https://skillmd.com/skills/thanhnguyxnorg/pixelcraft-accessibility
331. Sisa perisai terbaca per anggota (scan 19 Des 2026, Granblue
    Relink 2.1.1 menampilkan sisa Shield tiap anggota party): buff
    perisai/barrier wajib menampilkan sisa angka/segmen per hero di
    bar-nya, bukan hanya ikon ada/tidak; perisai yang habis terlihat
    habis sebelum pukulan berikutnya. Sumber:
    https://t.co/bwyDieDUjc
332. Pratinjau setting hidup (scan 19 Des 2026 11:51 WIB, Xbox XAG 114):
    setting yang mengubah tampilan (skala UI/teks, kurangi gerak/flash,
    kualitas efek, posisi dock) wajib pratinjau visual di konteks layar
    asli sebelum disimpan — pemain melihat akibatnya, bukan menebak dari
    label. Setting tanpa pratinjau atau pratinjau beda dari hasil asli =
    GAGAL. Sumber:
    https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-114-ui-context
333. Glosarium istilah bisa diketuk (scan 19 Des 2026, XAG 114): istilah
    khas game (Spirit, Tekad, Retak Mahkota, pity, afinitas) di deskripsi
    skill/quest/shop bisa diketuk membuka definisi singkat berangka di
    tempat, tanpa meninggalkan layar dan tanpa kehilangan pilihan/scroll.
    Jargon yang hanya dijelaskan di tutorial sekali lewat = GAGAL.
    Sumber sama gerbang 332.
334. Alpha bbox aset tidak menyentuh tepi (scan 19 Des 2026): bounding
    box alpha figur/ikon/struktur wajib margin transparan di semua sisi
    (sayap, senjata, rambut, efek tidak terpotong tepi file), diukur
    mesin per aset baru, bukan mata saja. Alpha menyentuh tepi =
    tersangka crop, GAGAL sampai dibuktikan crop sinematik disengaja.
    Melengkapi gerbang 17. Sumber:
    https://skills.neta.art/s/neta-skills/game-visual-qa
335. Z-fighting permukaan tumpang (scan 19 Des 2026): dua permukaan/
    lapisan sejajar di kedalaman sama (panel di atas panel, karpet di
    lantai, bayangan di tekstur) tidak boleh berkedip bergantian saat
    kamera/figur bergerak — dibuktikan video gerak, bukan screenshot
    diam. Kedip permukaan di lobby/battle = GAGAL. Sumber:
    https://archive.frozenlogic.org/tape-6/articles/laminitises.txt
336. Anggaran tap summon asimetris (scan 19 Des 2026): pity counter,
    sisa waktu banner, dan saldo diamond terlihat 0 tap di layar summon;
    summon pakai diamond yang sudah dimiliki maksimal 2 tap
    (summon → konfirmasi); jalur yang memicu pembelian uang asli sengaja
    lebih deliberate dan tidak pernah 1 tap dari tombol summon. Banner
    aktif wajib tersorot jelas dari banner kedaluwarsa/akan datang.
    Melengkapi gerbang 243/79. Sumber:
    https://teemo.dev/game-design/concepts/gacha-games/systems/ux-ui-and-accessibility/
337. Simbol mata uang locale tidak dobel (scan 19 Des 2026): harga dan
    saldo di semua locale/format angka menampilkan tepat satu simbol/
    ikon mata uang, posisi simbol konsisten, dan tidak ada sisa simbol
    locale lain menempel (kasus €$0.99). Diuji format ID + EN + angka
    terbesar. Sumber:
    https://www.drizz.dev/post/hud-menu-shop-regression-mobile-games
338. Redundant encoding bentuk (scan 19 Des 2026 12:51 WIB, WCAG 1.4.1):
    makna tidak pernah warna saja — buff/debuff/rarity/elemen/state
    wajib saluran kedua yang tidak tergantung persepsi warna (bentuk
    frame/siluet, ikon, pola arsir, label/angka, posisi tetap).
    Merah-vs-hijau dianggap tidak ada; pasangan dua seri pakai
    biru-oranye. Diuji grayscale + simulasi CVD (gerbang 42).
    Sumber: https://wizuslabs.com/blog/designing-games-for-colorblind-players/
    https://ocxly.com/color-blind-friendly-design.md
339. State disabled tetap terbaca (scan 19 Des 2026): tombol/elemen
    nonaktif kontras ≥3:1 terhadap background-nya plus petunjuk kedua
    (gembok, alasan, harga kurang) — memudar sampai hilang = GAGAL,
    walau WCAG membebaskan disabled dari 1.4.3.
340. Ukuran sudut ikon kunci (scan 19 Des 2026): ikon yang membawa
    makna gameplay (skill, status, elemen) tampil ≥24–32px setara
    1080p di HP; lebih kecil dari itu identitas wajib terbaca dari
    siluet saja (gerbang 66) atau ikon diperbesar.
    Sumber: https://sarahclaritystudios.com/chapter-4-ui-and-accessibility-icons-color-blind-safe-subtitles/
341. Frekuensi denyut UI (scan 19 Des 2026): pulse idle lambat
    (napas, bukan kedip), blink ≤1Hz, settle sesudah aksi 200–300ms,
    tidak ada flicker kontras tinggi >3Hz di elemen UI mana pun.
    Melengkapi gerbang 41 (flash) dan 63 (token timing).
342. Satu ikon satu makna (scan 19 Des 2026 13:51 WIB): ikon yang
    sama tidak boleh berarti beda antar layar (mis. bintang =
    favorit di satu layar, rarity di layar lain); favorit/rarity/
    elemen masing-masing simbol khas + label eksplisit bila perlu.
    Diuji dengan daftar ikon tanpa label: tebakan makna harus
    konsisten. Sumber: https://uipeeps.com/resources/game-ui-typography-icons
343. Glif mirip (scan 19 Des 2026 13:51 WIB): font shipping diuji
    di ukuran terkecil untuk pasangan 0/O, 1/l/I, 5/S, 8/B pada
    angka stat, kode, dan nama hero; bentuk harus beda jelas atau
    konteks (label satuan) membedakan. Sumber sama gerbang 342.
344. Elemen sisa (scan 19 Des 2026 13:51 WIB): sesudah ganti
    mode/fase/layar (battle→lobby, event fase 1→2, ultimate
    selesai) tidak ada indikator, banner, atau bar dari keadaan
    sebelumnya yang tertinggal tampil. Diuji screenshot tiap
    transisi. Sumber: https://skillmd.com/skills/abagames/auditing-game-screen-readability
345. Durasi teks sementara (scan 19 Des 2026 13:51 WIB): popup/
    banner/notifikasi tampil cukup lama untuk dibaca sesuai
    panjang teksnya (bukan hilang sebelum selesai dibaca) dan
    tidak menutupi tombol aksi utama selama tampil. Sumber sama
    gerbang 344.
346. Keadaan filter/sort bag (scan 19 Des 2026 14:51 WIB): filter
    aktif terlihat jelas, jumlah hasil tampil, hasil kosong punya
    state kosong + tombol reset filter — bag kosong karena filter
    tidak boleh terlihat seperti item hilang. Sort dua tingkat
    menunjukkan urutan prioritasnya. Sumber:
    https://www.sarahlirianoportfolio.com/hybrid/genshin-impact-ux-redesign
347. Penanda item beda-beda (scan 19 Des 2026 14:51 WIB): terpasang,
    favorit, dan tong-sampah/jual-massal masing-masing penanda
    bentuk+label berbeda, tidak hanya warna; item favorit/terpasang
    tidak ikut terhapus jual-massal tanpa peringatan eksplisit.
    Sumber: https://gbf.wiki/User:Umikin/Timeline
348. Biaya pengulangan otomatis di muka (scan 19 Des 2026 14:51 WIB):
    sebelum auto/sweep ×N jalan, tampil total energy, perkiraan
    drop, dan syarat berhenti (bag penuh/energy habis); sesudah
    jalan ringkasan hasil, bukan N popup berurutan. Sumber:
    https://www.arknights.global/news/5338
349. Siluet pratinjau jujur (scan 19 Des 2026 14:51 WIB): siluet/
    teaser hero berikutnya tidak memakai frame rarity, warna elemen,
    atau tanggal yang belum pasti; yang ditampilkan = yang akan
    rilis, tanpa elemen sisa versi lama. Sumber:
    https://en.namu.wiki/w/Limbus%20Company
350. Kesesuaian extent gambar vs hit (scan 19 Des 2026 15:51 WIB):
    extent yang digambar untuk bahaya/area efek (lingkaran AoE, zona
    boss, telegraph) wajib ≥ extent hit aktifnya selama seluruh
    durasi — gambar lebih kecil dari hit aslinya = pemain kena tanpa
    terlihat, GAGAL. Diuji frame awal/tengah/akhir telegraph.
    Sumber: https://skillmd.com/skills/abagames/auditing-game-screen-readability
351. Anggaran ekspansi teks piksel (scan 19 Des 2026 15:51 WIB):
    layar kritis dirender dengan string pseudo 130%, 150%, dan 200%
    panjang Inggris; tanpa truncasi di 150%, tanpa overlap bounds
    teks, fokus ring tetap terlihat. Melengkapi gerbang 50 dengan
    angka piksel, bukan hitungan karakter. Sumber:
    https://www.nezhaseo.com/article/ca4636f72702d67616d696e672d32343536.html
352. Font fallback tidak boleh diam (scan 19 Des 2026 15:51 WIB):
    computed style tiap teks kunci wajib font shipping, bukan system
    fallback yang mirip; dicek mesin (document.fonts + computed),
    bukan mata. Fallback tampil di layar mana pun = GAGAL. Sumber:
    https://skillmd.com/skills/skillmedev/design-qa-checklist-2
353. Tipografi wilayah aman (scan 19 Des 2026 15:51 WIB): nama
    wilayah/boss yang tampil sebagai karya huruf tidak menutupi
    wajah figur, bar HP/MP, atau tombol aksi, memudar ≤2,5 detik,
    dan bisa dihilangkan satu tap; huruf per faksi konsisten.
354. Intro boss bersih (kritik Zulfan 19 Des 2026 16:16 WIB, screenshot
    Thorn King dilingkari: "Knapa kadang ada screen kayak scan gtu?"):
    layar intro boss/miniboss tidak boleh menumpuk tipografi wilayah
    raksasa di belakang kartu intro, tidak ada panel opak besar yang
    menutup figur party, tidak ada seam/garis belah, label nama/HP
    tidak bertumpuk dengan judul intro, tombol START jelas dan bisa
    diklik. Nama boss tampil sekali sebagai tipografi intro itu
    sendiri; figur party utuh terlihat. Berlaku semua boss, miniboss,
    Fiend Hunt, arena, dan stage biasa dengan pola sama. Diuji
    screenshot intro beberapa boss beda wilayah + klik START.
355. Layar berat HP lemah tanpa scan/seam (kritik Zulfan 19 Des 2026
    16:17 WIB: "Sering itu, klo layarnya berat pasti ada kayak scan
    gtu"): di perangkat lemah (realme C53) layar berat — lobby,
    battle, boss intro, summon, formation, bag, event, arena, guild —
    tidak boleh tampil seperti scan: tidak ada seam vertikal/diagonal,
    frame setengah jadi, duplikasi panel/scene, atau figur kepotong
    selama loading/transisi. Transisi antar layar bersih (fade singkat,
    tanpa sapuan garis yang patah-patah di frame rate rendah), tidak
    menumpuk dua scene selama transisi. Diuji CPU throttling
    Playwright 4x-6x + viewport HP landscape, screenshot transisi
    antar layar berat.
356. Anggaran performa HP lemah terukur (scan888 19 Des 2026): mode
    ringan otomatis untuk perangkat lemah (deteksi deviceMemory/core/
    layar sentuh kecil + watchdog FPS nyata <24fps -> ringan + reload
    sekali): skala render lite 1.0 (canvas maks ~960x540), normal
    maks 1.5, partikel dihalving, glow preFX mati di lite. FPS/frame
    time + jumlah objek/tekstur per layar berat diukur dan dilaporkan
    sebelum/sesudah; canvas backing di atas resolusi layar HP tanpa
    alasan = GAGAL. Angka SwiftShader headless hanya relatif —
    verifikasi akhir tetap HP asli Zulfan.
357. Input tidak lengket saat interupsi (scan 19 Des 2026 16:51 WIB):
    pointerup, pointercancel, lostpointercapture, blur, dan
    visibilitychange semua melepas state tekan/drag/auto; tidak ada
    tombol atau drag nyangkut sesudah pindah app, rotasi, atau
    gesture sistem. Diuji: tekan tombol/drag daftar lalu pindah
    app/rotasi, kembali — state bersih, tap berikutnya normal.
    Sumber: https://skillmd.com/skills/felixarvid2/mobile-portrait-game-ui
358. Anggaran area HUD permanen terukur (scan 19 Des 2026 16:51 WIB):
    HUD tetap battle/lobby (di luar panel yang dibuka pemain)
    maksimal ~18% area layar landscape, diukur dari screenshot
    landscape HP, bukan kira-kira; figur dan arena tetap dominan.
    Sumber: https://play.gamecrew.ai/techniques/unity/adaptive-cross-platform-ui-mobile-desktop-vr
359. Info penting tidak hover-only (scan 19 Des 2026 16:51 WIB): di
    layar sentuh, tooltip/info yang hanya muncul saat hover = tidak
    ada; tap membuka sheet/panel info yang bisa di-scroll dan
    ditutup. Melengkapi gerbang 328 (hover bisa ditutup).
    Sumber: https://www.pipes.pink/design-system/patterns/mobile
360. Sesi suara mati penuh (scan 19 Des 2026 17:51 WIB): satu sesi
    penuh dimainkan tanpa suara — giliran, timer hampir habis, klaim
    siap, dan hasil battle tetap terbaca dari visual saja; cue yang
    hanya bunyi = GAGAL. Sumber:
    https://www.lacnova.com/articles/accessibility-in-mobile-games
361. Drag bag anti-hilang (scan 19 Des 2026 17:51 WIB): saat item
    diseret, slot tujuan dan sisa di tangan terlihat sebelum lepas;
    menutup bag/modal di tengah drag mengembalikan item ke asal
    tanpa mengubah state — item tidak pernah hilang karena jendela
    ditutup. Sumber:
    https://cobomakesgames.com/blog/game-inventory-ui-design/
362. Jeda streak terbaca (scan 19 Des 2026 17:51 WIB): kalender
    login menampilkan jeda streak tersedia/terpakai dan hari yang
    diselamatkan jeda ditandai beda dari hari login asli; streak
    tidak pernah reset diam-diam tanpa penjelasan di kalender.
363. Bonus event terbaca sebelum commit (scan 19 Des 2026 17:51 WIB):
    bonus hero event (persen mata uang) tampil di layar formasi
    sebelum battle dan sebagai baris terpisah di hasil battle;
    bonus tersembunyi yang baru ketahuan sesudah selesai = GAGAL.
364. Hold jadi toggle, tanpa input simultan/mash wajib (scan 19 Des 2026
    18:51 WIB, Xbox XAG 107): aksi tahan lama (tahan auto/repeat, tahan
    untuk info) wajib punya alternatif toggle atau tap; tidak ada aksi
    kritis yang mewajibkan dua input bersamaan atau tekan beruntun cepat
    (mash/QTE) tanpa jalur alternatif yang setara. Melengkapi gerbang
    85/87/96. Sumber:
    https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-107-input
365. Aktivasi saat lepas + seret keluar membatalkan (scan 19 Des 2026
    18:51 WIB, XAG 107): tombol aktif saat jari dilepas di dalam area,
    bukan saat disentuh; menekan lalu menyeret jari keluar area lalu
    lepas = batal, tidak ada aksi yang terpicu, terutama aksi mahal/
    destruktif. Diuji video: tekan-seret-keluar-lepas di tombol beli,
    summon, dan hapus. Sumber:
    https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-107-input
366. Layout cermin tangan kiri utuh (scan 19 Des 2026 18:51 WIB): mode
    tangan kiri mencerminkan seluruh zona aksi (tombol utama, skill,
    back, panel) secara konsisten di semua layar, bukan memindah satu
    tombol; teks dan ikon tidak ikut terbalik, badge tetap di sudut
    tombolnya. Diuji screenshot landscape kedua mode berdampingan.
367. Prompt mengikuti binding saat ini (scan 19 Des 2026 18:51 WIB):
    glyph/prompt tombol (keyboard maupun sentuh) menampilkan binding
    yang sedang aktif sesudah pemain mengubahnya, bukan default;
    prompt default sesudah remap = GAGAL. Melengkapi gerbang 60.
    Sumber: https://blog.jiteshprakash.com.np/blog/accessibility-in-game-design/
368. Odds/pity selalu tampil + kontras AAA (scan 19 Des 2026 19:51 WIB,
    riset UX gacha): di layar summon 6 bar, pity counter (sekarang/
    ambang), waktu akhir banner, dan saldo mata uang selalu tampil
    tanpa tap; tabel odds lengkap maksimal 1 tap; teks odds kontras
    ≥7:1. Odds/pity tersembunyi di submenu dalam = GAGAL. Sumber:
    https://teemo.dev/game-design/concepts/gacha-games/systems/ux-ui-and-accessibility/
369. Reveal summon serentak = anggaran flash (scan 19 Des 2026 19:51 WIB):
    reveal 10 kartu serentak + burst + kilau duplikat dihitung satu
    rangkaian flash terhadap gerbang 41; reveal wajib stagger
    (mis. ±90ms per kartu) supaya tidak melebihi 3 flash/detik.
    Diuji rekaman reveal hasil terburuk (semua rarity tinggi).
    Sumber: https://teemo.dev/game-design/concepts/gacha-games/systems/ux-ui-and-accessibility/
370. Grid hasil reflow teks 200% (scan 19 Des 2026 19:51 WIB): saat
    ukuran teks 200%, grid hasil summon berubah susunan (mis. 5×2 →
    2×5 scroll) tanpa memotong label rarity/nama; label terpotong
    atau tumpang = GAGAL. Melengkapi gerbang 330.
371. Animasi menu saat pause (scan 19 Des 2026 19:51 WIB, Starlace UI
    Kit): menu, counter mata uang, transisi, dan reveal tetap bergerak
    saat gameplay pause (unscaled time); UI membeku mengikuti pause
    game = GAGAL. Diuji: pause di tengah battle lalu buka bag/shop.
    Sumber: https://mayklayn.itch.io/starlace-ui-kit
372. Tutorial bisa diulang + pengingat kontrol/tujuan (scan 19 Des 2026
    20:51 WIB, Game Accessibility Guidelines intermediate): sesudah
    tutorial wajib selesai (gerbang 210), pemain bisa memutar ulang
    tutorial/instruksi dari menu bantuan kapan pun; layar pause/HUD
    menampilkan tujuan saat ini dan ringkasan kontrol yang berlaku.
    Ajaran yang hanya muncul sekali lalu hilang = GAGAL. Sumber:
    https://gameaccessibilityguidelines.com/intermediate/
373. Densitas HUD bisa diatur + kata penting disorot (scan 19 Des 2026
    20:51 WIB): pemain bisa mengurangi kepadatan HUD battle/lobby
    (sembunyikan elemen non-kritis) tanpa kehilangan info wajib; kata
    kunci instruksi quest/dialog disorot visual dan info esensial
    tidak disampaikan teks saja (ikon/gambar pendamping). Sumber:
    https://gameaccessibilityguidelines.com/intermediate/
374. State partial jujur (scan 19 Des 2026 20:51 WIB): bila sebagian
    data/aset gagal muat, bagian yang berhasil tetap tampil dan bisa
    dipakai, bagian gagal menampilkan retry sendiri — bukan layar
    error total yang membuang yang sudah berhasil. Diuji dengan
    memblokir sebagian request. Sumber:
    https://ui-craft.smoothui.dev/docs/state-design
375. Slot save ber-thumbnail + tujuan terakhir (scan 19 Des 2026
    20:51 WIB, GAG intermediate): tiap slot save/export menampilkan
    thumbnail gameplay terakhir, chapter, dan tujuan berikutnya,
    supaya pemain yang kembali sesudah lama tahu posisi tanpa memuat
    dulu. Thumbnail basi dari save lain = GAGAL. Sumber:
    https://gameaccessibilityguidelines.com/intermediate/
376. Tes silau + brightness rendah (scan 19 Des 2026 21:51 WIB): layar
    kunci (lobby, battle, summon, shop) diuji di brightness rendah dan
    simulasi silau cahaya luar — teks, harga, dan ikon tetap terbaca;
    kontras yang hanya lolos di ruangan gelap = GAGAL. Melengkapi
    gerbang 35/100. Sumber:
    https://www.gamenexa.com/mobile-game-ui-ux-design/
    https://toziagency.com/blog/mobile-game-ui-art-checklist/
377. Pusat layar bersih dari HUD (scan 19 Des 2026 21:51 WIB): tengah
    layar battle/lobby milik figur dan aksi; HUD dikelompokkan di sudut/
    tepi, elemen yang hanya tampil saat berubah disembunyikan saat diam.
    Panel/bar menutupi figur fokus di tengah = GAGAL. Sumber:
    https://www.lacnova.com/articles/game-ui-design-for-small-screens
378. State pressed tidak menggeser layout (scan 19 Des 2026 21:51 WIB):
    pressed/selected/disabled mengubah warna/opacity/skala visual saja,
    bukan batas layout — elemen tetangga tidak bergeser satu piksel pun
    saat tombol ditekan. Layout melompat karena state = GAGAL.
    Melengkapi gerbang 57. Sumber:
    https://git.jp-visser.nl/janpeter/scrum4me-docker/src/commit/0df7b2bdffaa25800d78949223766fc8935fd319/skills/artifacts/ui-ux-pro-max/references/pro-rules.md
379. Token ikon satu set (scan 19 Des 2026 21:51 WIB): ukuran tampil dan
    ketebalan stroke ikon satu bahasa token di semua layar (skill, item,
    material, menu) — ikon campur ukuran/stroke acak antar layar =
    GAGAL, walau tiap ikon sendirian bagus. Melengkapi gerbang 5/66.
380. Ornamen panel di sudut/header saja (scan 19 Des 2026 22:51 WIB):
    ukiran/ornamen dark fantasy terkonsentrasi di sudut dan header
    panel; bidang tengah tempat teks bersih dan rata. Ornamen
    menimpa/mengganggu keterbacaan teks di tengah = GAGAL.
    Sumber: https://meowa.ai/showcases/sc_gen_812928/
381. Emas hemat (scan 19 Des 2026 22:51 WIB): emas hanya trim tipis,
    stud sudut, dan state fokus; bidang besar tetap gelap tenang,
    tanpa neon dan tanpa putih/hitam murni. Panel emas menyala
    memenuhi layar = GAGAL. Melengkapi gerbang larangan bulet
    kuning/kotak. Sumber: https://meowa.ai/showcases/sc_gen_812928/
382. Panel 9-slice tiga ukuran (scan 19 Des 2026 22:51 WIB): panel
    dan tombol bertekstur diuji di tiga ukuran (kecil, sedang,
    selebar layar) — tepi/sudut utuh, tengah melar tanpa distorsi
    ukiran. Tekstur meregang di satu ukuran saja = GAGAL.
    Melengkapi gerbang 65. Sumber:
    https://itch.io/devlog/1821742/v20-major-update-72-16x16-icons-9-slice-pixel-font-godot-theme-added.amp
383. Lima state tombol bukan warna saja (scan 19 Des 2026 22:51 WIB):
    normal, hover/fokus, pressed, disabled, dan selected masing-
    masing terbedakan lewat bentuk/ikon/label juga, bukan cuma
    perubahan warna — pemain buta warna tetap bisa membedakan.
    State yang hanya beda hue = GAGAL. Sumber:
    https://itch.io/devlog/1821742/v20-major-update-72-16x16-icons-9-slice-pixel-font-godot-theme-added.amp
384. Kontrol tangkapan ganda (scan 19 Des 2026 23:51 WIB): tiap
    layar regresi ditangkap tiga kali — before, before-again,
    after; diff before vs before-again adalah lantai noise, dan
    after hanya GAGAL bila diff-nya melebihi kontrol itu. Tanpa
    kontrol, flake animasi/antialias tidak bisa dibedakan dari
    regresi asli. Melengkapi gerbang 276/279. Sumber:
    https://www.indiecore.net/blog/visual-regression-test-refactor-pixel-diff/
385. Tunggu sinyal siap, bukan delay tetap (scan 19 Des 2026
    23:51 WIB): tangkapan QC hanya diambil sesudah font, atlas,
    dan aset async melaporkan siap; screenshot sesudah sleep
    tetap yang kadang menangkap font fallback/aset belum termuat
    = bukti tidak sah. Sumber:
    https://dev.to/juegostudiosofficial/automating-screenshot-regression-tests-for-game-ui-a-small-team-setup-263d
386. Variabel palet root sama antar build (scan 19 Des 2026
    23:51 WIB): selain diff piksel, semua variabel warna palet
    di root halaman dibaca dan dibandingkan antar build — palet
    bergeser diam-diam walau diff piksel kecil = GAGAL. Sumber:
    https://www.indiecore.net/blog/visual-regression-test-refactor-pixel-diff/
387. Frame tengah-animasi UI (scan 19 Des 2026 23:51 WIB): state
    transisi ditangkap di milidetik tetap (tombol mid-press,
    popup mid-close) dengan animasi dibekukan di titik yang
    disepakati kedua run — layout pecah hanya di tengah animasi
    tetap ketahuan, bukan cuma state diam. Sumber:
    https://www.indiecore.net/blog/visual-regression-test-refactor-pixel-diff/
388. Label aksesibel kontrol ikon-saja (scan 20 Des 2026 00:51 WIB):
    tiap tombol yang hanya ikon punya nama aksesibel berisi aksinya
    (aria-label "Tutup bag", bukan "button"/nama file ikon) dan
    urutan fokus mengikuti urutan visual layar. Kontrol ikon tanpa
    nama atau fokus melompat acak = GAGAL. Sumber:
    https://migulko.eu/blog/mobile-app-accessibility-checklist/
389. Panjang baris dan line-height teks (scan 20 Des 2026 00:51 WIB):
    teks dialog/lore/deskripsi di HP 35–60 karakter per baris dengan
    line-height 1.5–1.75; baris selebar layar penuh atau rapat
    bertumpuk = GAGAL walau font-nya terbaca. Sumber:
    https://skills.Love/skills/ui-ux-pro-max/references/quick-reference.md
390. Aksi utama zona ibu jari, destruktif terpisah (scan 20 Des 2026
    00:51 WIB): aksi utama layar di paruh bawah/jangkauan ibu jari
    landscape; tombol destruktif (hapus/jual/reset) berjarak jelas
    dari aksi sering dan tidak di posisi yang biasa terpencet.
    Destruktif menempel di tombol utama = GAGAL. Melengkapi gerbang
    target sentuh. Sumber:
    https://migulko.eu/blog/mobile-app-accessibility-checklist/
391. Truncation ber-ellipsis + jalan ke teks penuh (scan 20 Des 2026
    00:51 WIB): label yang terpotong wajib ellipsis dan bisa dibuka
    teks penuhnya (tap/tooltip/panel detail); wrap lebih diutamakan
    daripada potong. Teks kepotong diam-diam tanpa tanda dan tanpa
    cara membaca utuhnya = GAGAL. Melengkapi gerbang 213. Sumber:
    https://skills.Love/skills/ui-ux-pro-max/references/quick-reference.md
392. Pusat layar bebas chrome permanen (scan 20 Des 2026 01:51 WIB):
    tengah layar hanya untuk banner transien (wave start, combo,
    peringatan) satu per satu, tidak bertumpuk dan tidak menutupi
    hero/boss/jalur keputusan berikutnya; tidak ada panel/tombol
    permanen di pusat. Chrome permanen di tengah = GAGAL.
    Melengkapi gerbang 1/73. Sumber:
    https://skillmd.com/skills/kyh/game-ui
393. HUD update event-driven (scan 20 Des 2026 01:51 WIB): elemen
    HUD/panel hanya diperbarui saat nilainya berubah; DOM tidak
    di-rebuild per frame atau oleh timer di bawah jari pemain
    (tap mengenai elemen yang baru diganti = tap hilang). Panel
    berkedip/ber-render ulang terus = GAGAL. Sumber:
    https://skillmd.com/skills/felixarvid2/mobile-portrait-game-ui
394. Hierarki HUD berzona (scan 20 Des 2026 01:51 WIB): urutan
    dominasi visual tetap status hidup (HP/energy) > objektif/
    progres > feedback sesaat > flavor; elemen flavor tidak boleh
    lebih dominan dari HP/objektif di screenshot mana pun.
    Flavor mengalahkan status = GAGAL. Melengkapi gerbang 58.
    Sumber: https://skillmd.com/skills/kyh/game-ui
395. Instruksi kontrol tidak selama battle (scan 20 Des 2026
    01:51 WIB): teks cara main/kontrol hanya di tutorial, pause,
    atau layar persiapan; selama battle berjalan tidak ada
    instruksi kontrol menetap di HUD. Instruksi menetap saat
    bertarung = GAGAL. Sumber:
    https://skillmd.com/skills/kyh/game-ui
396. Popup fleksibel di HP pendek (scan 20 Des 2026 02:51 WIB):
    popup/modal tidak bertinggi tetap kaku — max-height mengikuti
    tinggi viewport dinamis (dvh), isi popup scroll di dalam,
    judul dan tombol konfirmasi/batal tetap terlihat tanpa scroll
    di layar terpendek yang didukung. Tombol konfirmasi terdorong
    keluar layar atau menempel gesture bar = GAGAL. Melengkapi
    gerbang sticky header/footer. Sumber:
    https://dev.to/hano/5-reasons-your-unity-mobile-ui-breaks-across-devices-5a94
397. Uji inset notch paksa + perangkat asli (scan 20 Des 2026
    02:51 WIB): QC layout wajib menyertakan run dengan inset
    safe-area dipaksa (notch/punch-hole/gesture bar disimulasikan)
    dan screenshot perangkat/browser asli, bukan hanya editor/
    viewport bersih — env(safe-area-inset-*) bernilai 0 di banyak
    iframe/editor sehingga tabrakan status bar tidak terlihat.
    Hanya lolos di viewport bersih = GAGAL. Melengkapi gerbang
    lapisan safe-area. Sumber:
    https://docs.gametegra.com/guide/best-practices.html dan
    https://skillmd.com/skills/maomaochong-ai/mobile-ui-design
398. Fullscreen jujur + tanpa scroll bleed (scan 20 Des 2026
    02:51 WIB): tombol fullscreen disembunyikan/diganti bila
    document.fullscreenEnabled false (iPhone Safari, iframe),
    bukan tombol mati yang tidak bereaksi; root game setinggi
    100dvh dan scroll hanya di region dalam, body tidak ikut
    scroll/overscroll. Tombol fullscreen mati atau halaman ikut
    bergeser di belakang panel = GAGAL. Sumber:
    https://skillmd.com/skills/felixarvid2/mobile-portrait-game-ui
399. Matriks aspek × skala font bersamaan (scan 20 Des 2026
    02:51 WIB): layar kritis diuji pada kombinasi rasio aspek
    (termasuk layar pendek landscape dan tablet) DENGAN skala font
    terbesar bersamaan, bukan satu variabel sekali jalan — popup
    yang lolos di 16:9 font normal bisa pecah di layar pendek
    font besar. Hanya uji satu sumbu = GAGAL. Melengkapi gerbang
    matriks resolusi dan pseudo-lokalisasi. Sumber:
    https://dev.to/hano/5-reasons-your-unity-mobile-ui-breaks-across-devices-5a94
400. Error menempel penyebabnya (scan 20 Des 2026 03:51 WIB): pesan
    error wajib tampil dekat field/aksi yang menyebabkannya dan
    terbedakan dari teks bantuan lewat ikon/bentuk, bukan hanya
    warna — error jauh dari field atau mirip helper text sampai
    tidak terlihat sebagai error = GAGAL. Sumber:
    https://juliapottinger.com/resources/visual-qa-checklist/
401. Isyarat audio punya alternatif visual (scan 20 Des 2026
    03:51 WIB): setiap isyarat suara penting (fase boss berubah,
    ultimate siap, peringatan serangan) wajib penanda visual
    bersamaan; informasi yang hanya disampaikan suara = GAGAL.
    Melengkapi gerbang haptic/subtitle. Sumber:
    https://kelinacowellqa.github.io/Manual-QA-Portfolio-Kelina-Cowell/articles/mobile-game-qa-checklist.html
402. Baseline label-angka sebaris (scan 20 Des 2026 03:51 WIB):
    label dan angka/ikon dalam satu baris sejajar baseline teks
    yang sama, padding kiri-kanan kotak teks seimbang; baris
    yang melayang beda tinggi atau teks menempel satu sisi =
    GAGAL. Sumber: https://skillmd.com/skills/dimmkirr/visual-qa
403. Rasio padding vertikal blok konten (scan 20 Des 2026
    03:51 WIB): blok konten terpusat diuji rasio padding
    atas:bawahnya — lebih timpang dari 60/40 tanpa alasan
    komposisi (figur/boss) = GAGAL, walau tidak ada elemen
    tumpang tindih. Sumber:
    https://skillmd.com/skills/dimmkirr/visual-qa
404. Mode forced-colors (scan 20 Des 2026 04:51 WIB): layar kunci
    diuji dengan forced-colors aktif (emulasi DevTools/Playwright
    forcedColors) — browser mengganti warna teks/latar/border ke
    palet sistem dan menghapus shadow/gradien, jadi state terpilih,
    fokus, ikon, dan tepi panel/tombol wajib tetap terlihat lewat
    border/outline nyata dan warna sistem (CanvasText, ButtonText,
    Highlight), ikon SVG fill currentColor. Tombol yang bentuknya
    hanya dari background + box-shadow sampai hilang, atau
    forced-color-adjust: none di seluruh halaman, = GAGAL; opt-out
    hanya elemen yang warnanya adalah maknanya (swatch rarity).
    Sumber: https://css.dev/at-rules/forced-colors
    https://www.css-architecture.com/advanced-theming-dark-mode-implementation/forced-colors-high-contrast-mode/supporting-windows-high-contrast-with-forced-colors/
405. Override spasi teks WCAG 1.4.12 (scan 20 Des 2026 04:51 WIB):
    semua layar teks diuji dengan empat override bersamaan —
    line-height 1,5x, jarak sesudah paragraf 2x, letter-spacing
    0,12em, word-spacing 0,16em — tanpa kehilangan konten/fungsi:
    tidak ada teks terpotong container fixed-height, label tombol/
    badge/tab tidak overlap ikon, ellipsis tidak menyembunyikan
    satu-satunya jalan ke teks penuh. Container teks memakai
    min-height dan overflow terlihat/scroll, bukan height tetap +
    overflow hidden; spacing tidak dikunci !important. Melengkapi
    gerbang 35/50. Sumber:
    https://www.w3.org/WAI/WCAG21/Understanding/text-spacing.html
406. Hemat data jujur (scan 20 Des 2026 04:51 WIB): sinyal
    Save-Data (navigator.connection.saveData / header) dan toggle
    hemat data di Settings dihormati — latar/figur varian ringan,
    tanpa prefetch/preload spekulatif, video/animasi berat jadi
    poster tap-untuk-putar, font esensial saja; konten dan fungsi
    sama persis, hanya bobot yang turun, dan hanya berkas varian
    terpilih yang benar-benar diunduh (dibuktikan daftar request,
    bukan niat kode). prefers-reduced-data belum didukung stabil,
    jadi tidak boleh jadi satu-satunya sinyal. Mode hemat yang
    menghilangkan fitur/hadiah atau tetap mengunduh aset berat =
    GAGAL. Sumber: https://prefers-reduced-data.com/
    https://uiround.com/answers/what-is-the-save-data-header-and-how-should-a-site-respond
407. Decode gambar di luar main thread (scan 20 Des 2026 04:51
    WIB): sprite sheet/background/figur besar tidak boleh
    di-drawImage sebelum ter-decode — decode sinkron membekukan
    frame puluhan ms di HP kentang. Jalur decode benar per
    browser (createImageBitmap dari Blob di Chromium, Image.decode()
    di Firefox/WebKit — kebalikannya justru memblokir), decode
    dibatasi konkurensinya dan dimulai sebelum layar butuh
    (hover/fokus/niat navigasi), bitmap dilepas sesudah dipakai.
    Dibuktikan trace: tidak ada event Image Decode panjang di main
    thread saat ganti layar/scroll bag. Sumber:
    https://lfcfoundry.github.io/JS-modules/modules/image-decode/index.html
    https://www.frontend-performance.com/image-media-optimization/image-decoding-and-placeholders/avoiding-main-thread-image-decode-jank/
408. Gutter scrollbar stabil (scan 20 Des 2026 05:51 WIB): daftar dan
    panel scroll (bag, roster, quest, shop) tidak menggeser layout
    menyamping saat scrollbar muncul/hilang atau modal mengunci
    scroll — ruang gutter direservasi (`scrollbar-gutter: stable`
    pada container scroll) dan posisi tombol/teks diuji sebelum dan
    sesudah isi melewati satu layar. Layout melompat selebar
    scrollbar = GAGAL. Melengkapi gerbang 57/72. Sumber:
    https://skillmd.com/skills/diyarfirasmusa/layout-shift
    https://blog.browserux.com/5-modern-css-features-your-reset-sheet-is-probably-missing-in-2026
409. Font tidak menggeser teks (scan 20 Des 2026 05:51 WIB): font
    web memakai `font-display: swap` dengan fallback metric-matched
    (`size-adjust`, `ascent-override` pada @font-face fallback),
    preload hanya berkas font first-paint; teks tidak hilang
    (FOIT) dan tidak melompat saat font asli tiba. Dibuktikan
    screenshot/throttle jaringan lambat di layar judul dan lobby.
    Sumber: https://skillmd.com/skills/diyarfirasmusa/layout-shift
410. Panel responsif ke container, bukan viewport (scan 20 Des 2026
    05:51 WIB): kartu/panel yang sama tampil di layar penuh dan di
    modal/panel sempit wajib menyesuaikan lebar container-nya
    (container query atau layout cair terukur), bukan breakpoint
    viewport — panel di modal sempit yang memakai layout layar
    lebar sampai teks/ikon sesak atau terpotong = GAGAL. Diuji
    panel yang sama di dua lebar container pada viewport sama.
411. Judul tidak yatim (scan 20 Des 2026 05:51 WIB): heading memakai
    `text-wrap: balance`, paragraf `text-wrap: pretty`; baris
    terakhir judul/deskripsi yang hanya berisi satu kata pendek
    menggantung, atau dua baris judul timpang ekstrem, = GAGAL.
    Diuji pada nama hero/quest terpanjang. Sumber:
    https://good-css.com/the-reset
412. Audit pasangan rarity ΔE + achromatopsia (scan 20 Des 2026
    06:51 WIB): selain protanopia/deuteranopia/tritanopia/grayscale,
    pasangan warna yang maknanya beda (rarity bersebelahan mis.
    biru SR vs violet SSR, HP merah vs stamina hijau, elemen
    mirip) diukur jarak warnanya sesudah simulasi CVD termasuk
    achromatopsia; pasangan yang runtuh jadi sama wajib sinyal
    kedua (bentuk/label/pola/posisi), bukan sekadar "kelihatan
    beda" di mata normal. Sumber:
    https://87analytics.itch.io/87-chromavision-studio
    https://sunasty.com/guides/test-an-image-for-color-blindness/
413. Uji blur/tepi runtuh (scan 20 Des 2026 06:51 WIB): screenshot
    layar kunci diburamkan bertahap (simulasi penglihatan rendah /
    layar kecil HP kentang) — sinyal kritis (kawan vs lawan,
    siap ultimate, peringatan boss, rarity, tombol aktif vs mati)
    wajib tetap terpisah lewat bentuk/label/posisi sesudah blur,
    bukan hanya hue tajam. Sinyal yang hilang duluan saat blur =
    GAGAL. Sumber:
    https://www.gamebob.dev/en/utilities/categories/game-development/game-ui-accessibility-stress-tester/
414. Lipat/putar tanpa kehilangan keadaan (scan 20 Des 2026
    06:51 WIB): fold/unfold, rotasi, dan resize jendela di tengah
    layar (bag ter-scroll, panel terbuka, nama guild terketik,
    formasi setengah diatur) wajib mempertahankan keadaan dan
    posisi scroll; engsel/gesture bar tidak memotong konten
    penting jadi dua. Keadaan hilang atau panel reset sesudah
    lipat/putar = GAGAL. Melengkapi gerbang 248. Sumber:
    https://quality-assurance.cc/en/blog/layout-testing-different-screens-09-07/
415. Siklus fullscreen + banner lengket (scan 20 Des 2026 06:51
    WIB): masuk-keluar fullscreen dan tampil-sembunyi banner
    lengket (pengumuman/event) diuji langsung — semua tombol,
    teks, dan bar tetap di tempat, tidak terpotong tepi, tidak
    tertutup banner, dan tidak ada scroll halaman bocor.
    Layout yang hanya benar di keadaan awal = GAGAL. Sumber:
    https://yandex.com/dev/games/doc/en/requirements/1/10
416. Regresi tiga zona sesudah perubahan UI (scan 20 Des 2026
    07:51 WIB): setiap perubahan UI diuji smoke test tiga zona —
    HUD (bar, mata uang, tracker), menu (semua layar atas tanpa
    layout shift/terpotong, back ke induk benar), shop (tile, harga,
    badge promo utuh) — di portrait+landscape dan teks besar.
    Satu zona rusak sesudah perubahan = GAGAL. Sumber:
    https://www.drizz.dev/post/hud-menu-shop-regression-mobile-games
417. Mock/preview beda visual, tanpa konsumsi (scan 20 Des 2026
    07:51 WIB): mode mock/practice/preview tampil beda jelas dari
    run asli (label + bingkai/warna), tidak mengonsumsi tiket,
    energy, atau percobaan, dan hasil mock tidak pernah tercatat
    sebagai skor/rekor asli. Mock yang terlihat seperti run asli
    atau diam-diam memotong tiket = GAGAL. Sumber:
    https://bluearchive.wiki/wiki/Joint_Firing_Drill
418. Jarak ke tier berikutnya selalu tampil (scan 20 Des 2026
    07:51 WIB): layar skor tier (latihan/arena/event) menampilkan
    skor sekarang, tier yang sudah dicapai, dan selisih persis ke
    tier hadiah berikutnya; hadiah tier yang belum dicapai terlihat
    tapi tidak terlihat sudah dimiliki. Pemain harus menebak
    kekurangan skor = GAGAL. Sumber:
    https://bluearchive.wiki/wiki/Joint_Firing_Drill
419. Jadwal buka bertahap jujur (scan 20 Des 2026 07:51 WIB):
    konten yang terbuka bertahap (situs uji, fase event, node
    musim) menampilkan tanggal/jam buka dan hitung mundur yang
    benar di zona waktu pemain; yang belum buka terlihat terkunci
    dengan alasannya, yang sudah buka tidak tampil terkunci.
    Hitung mundur salah zona waktu atau kunci tanpa alasan =
    GAGAL. Sumber:
    https://www.gamermir.com/arknights/articles/arknights-ink-wash-operation-rotation-2-event
420. Setting tersimpan wajib diterapkan (scan 20 Des 2026 08:51 WIB):
    setiap setting yang tersimpan (skala teks, kurangi gerak, HUD,
    hemat data) wajib benar-benar mengubah tampilan/perilaku saat itu
    juga dan sesudah reload; setting yang hanya tersimpan di storage
    tanpa diterapkan = GAGAL. Dibuktikan ubah setting → screenshot
    beda → reload → tetap beda. Sumber:
    https://github.com/aomarai/delta/issues/168
421. Checklist gerbang ke bukti per baris (scan 20 Des 2026 08:51 WIB):
    laporan QC memetakan tiap gerbang yang relevan ke status + bukti
    (screenshot/trace/angka) per baris; gerbang tanpa bukti dianggap
    belum lolos, bukan lolos diam-diam. Kriteria keluar adalah
    checklist itu sendiri lolos, bukan kesan umum. Sumber:
    https://github.com/aomarai/delta/issues/168
422. Skala teks independen skala GUI (scan 20 Des 2026 08:51 WIB):
    ukuran teks UI bisa diskala ±75–200% terpisah dari skala GUI/
    layout game; menaikkan teks tidak mengecilkan target sentuh di
    bawah 48dp dan tidak memotong label. Diuji di 75%, 100%, 200%
    pada lobby, bag, dan battle. Sumber:
    https://github.com/aomarai/delta/issues/168
    https://www.floow.design/blog/mobile-app-accessibility
423. Tema kontras tinggi satu token (scan 20 Des 2026 08:51 WIB):
    tema gelap/terang/kontras-tinggi berbagi nama token semantik yang
    sama; tidak ada warna hardcode per layar yang lolos dari tema.
    Beralih tema tidak mengubah layout, hanya warna, dan kontras
    teks tetap ≥4.5:1 di semua tema. Sumber:
    https://github.com/aomarai/delta/issues/168
    https://www.mbuilds.studio/writing/mobile-ui-standards
424. Tab Aksesibilitas terpusat (scan 20 Des 2026 09:51 WIB): semua
    setting aksesibilitas (skala teks, kurangi gerak/flash, subtitle,
    kontras, haptic, kecepatan battle) terkumpul di satu tab
    berlabel jelas, bukan tersebar; daftar fitur yang ditampilkan
    hanya yang benar-benar berfungsi. Fitur aksesibilitas yang
    disembunyikan atau diklaim tapi tidak jalan = GAGAL. Sumber:
    https://datafield.dev/video-game-design/appendices/appendix-i-accessibility-checklist.html
425. Kecepatan animasi battle bisa diatur (scan 20 Des 2026
    09:51 WIB): pemain bisa memperlambat/mempercepat animasi battle
    (mis. 0,5x/1x/2x) dari setting dan dari HUD battle; mengubah
    kecepatan tidak mengubah hasil, urutan giliran, atau timer.
    Kecepatan terkunci satu nilai = GAGAL. Sumber:
    https://datafield.dev/video-game-design/appendices/appendix-i-accessibility-checklist.html
426. Subtitle nyala default (scan 20 Des 2026 09:51 WIB): subtitle
    dialog/cutscene nyala secara default, atau bisa dinyalakan
    sebelum suara pertama berbunyi; pemain yang mematikan suara
    tidak kehilangan adegan pembuka. Subtitle default mati dan baru
    bisa dinyalakan sesudah cutscene mulai = GAGAL. Sumber:
    https://unity.com/blog/video-game-accessibility-basics
427. Uji akhir simulasi akses (scan 20 Des 2026 09:51 WIB): sebelum
    rilis, satu putaran penuh diuji dalam tiga simulasi — suara mati
    total (semua tujuan tetap bisa diselesaikan), simulasi buta
    warna tiga tipe (semua info penting tetap terbaca), dan satu
    tangan ibu jari (semua aksi utama terjangkau). Satu simulasi
    gagal menyelesaikan alur utama = GAGAL. Sumber:
    https://datafield.dev/video-game-design/appendices/appendix-i-accessibility-checklist.html
    https://unity.com/blog/video-game-accessibility-basics
428. Toggle fullscreen + resize tengah sesi (scan 20 Des 2026
    10:51 WIB): masuk/keluar fullscreen, resize jendela, dan
    rotasi di tengah layar mana pun (lobby, bag scroll tengah,
    battle, popup terbuka) tidak menggeser layout, tidak
    menghilangkan posisi scroll/state, dan tidak memotong elemen
    penting. Diuji toggle dua arah di tiap layar kunci; layout
    rusak sesudah toggle = GAGAL. Sumber:
    https://yandex.com/dev/games/doc/en/requirements/1/10
429. Overlay sementara muncul-hilang bersih (scan 20 Des 2026
    10:51 WIB): sesudah banner/toast/keyboard HP muncul lalu
    hilang, layout kembali persis seperti sebelum overlay — tidak
    ada sisa geser, ruang kosong, atau elemen tertutup permanen.
    Diuji tampilkan-sembunyikan overlay di lobby, bag, dan shop;
    sisa perubahan layout = GAGAL. Sumber:
    https://yandex.com/dev/games/doc/en/requirements/1/10
430. Popup panjang scroll internal (scan 20 Des 2026 10:51 WIB):
    popup/modal dengan isi panjang wajib scroll di dalam popup;
    judul, tombol tutup, dan tombol aksi utama tetap terlihat di
    layar terkecil dan rasio tersempit, popup tidak meluber keluar
    layar. Popup kaku yang memotong isi atau menyembunyikan tombol
    aksi = GAGAL. Sumber:
    https://dev.to/hano/5-reasons-your-unity-mobile-ui-breaks-across-devices-5a94
431. Teks kotak scroll dinilai lebarnya (scan 20 Des 2026 10:51
    WIB): teks panjang di kotak scroll vertikal bukan truncation
    selama bisa di-scroll dan indikator scroll terlihat; yang
    GAGAL adalah potong horizontal, teks lebih lebar dari kotak,
    atau scroll tanpa indikator sehingga pemain mengira teks
    habis. Sumber:
    https://www.spectertest.dev/docs/advanced/ui-sweep

432. Background/preview bersih dari overlay terbakar (kritik Zulfan 20 Des 2026 11:50 WIB, screenshot Chapter 9 Vayne Rebellion): aset background chapter/lobby/skin preview dilarang membawa shadow siluet figur, ring/lingkaran target, panah, segitiga, rumah, garis, atau penanda UI terbakar di gambar. Audit contact sheet SEMUA background (stagebg 18 + scene-bg + lobby) dan skin preview sebelum preview/deploy; satu overlay terbakar = GAGAL semua sejenis, ganti aset bersih tool generate, naikkan versi cache aset.
432. Pecah bukan harga mode ringan (kritik Zulfan 20 Des 2026 11:52
    WIB lobby "pecah-pecah, berat banget"): mode ringan TIDAK boleh
    menurunkan skala render di bawah piksel fisik layar (skala 0,85 =
    canvas di-upscale 1,57x di HP = pecah), antialias mati, atau
    roundPixels nyala. Beban dipotong dari compositing (canvas
    opaque, overlay dither/backdrop-filter mati), partikel, filter,
    dan kerja per-frame — bukan resolusi. Dibuktikan screenshot HP
    lobby tajam + angka skala/canvas vs CSS/DPR.
433. Tekstur besar wajib mipmap/linear (20 Des 2026): background/
    figur resolusi lebih besar dari ukuran tampil di-downscale
    dengan mipmap linear, bukan nearest/tanpa mipmap yang
    shimmer/pecah saat bergerak. Satu layar pecah = audit semua
    layar (lobby, roster, summon, shop, guild, arena, labyrinth,
    chapters, quests, battle) screenshot 915x412.
434. FPS headless bukan bukti HP (20 Des 2026): angka FPS
    swiftshader headless hanya pembanding relatif antar-build;
    klaim ringan di realme C53 hanya dari tes HP asli. Laporan QC
    wajib menyebut kekurangan itu, bukan menyamarkan angka headless
    sebagai FPS HP.
432. Drift komponen antarlayar (scan 20 Des 2026 11:51 WIB): komponen
    yang sama (tombol utama, panel, badge, bar resource) wajib satu
    token desain di semua layar — pembaruan gaya yang hanya masuk
    sebagian layar dan menyisakan gaya lama di layar lain = GAGAL.
    Audit screenshot semua layar kunci berdampingan, bukan layar yang
    baru diubah saja. Sumber:
    https://www.drizz.dev/post/hud-menu-shop-regression-mobile-games
433. Simbol mata uang ganda (scan 20 Des 2026 11:51 WIB): harga tidak
    pernah tampil dengan dua simbol mata uang sekaligus (mis. €$0.99)
    atau simbol yang salah locale; satu formatter harga untuk shop,
    summon, dan hadiah, diuji di locale berbeda. Sumber:
    https://www.drizz.dev/post/hud-menu-shop-regression-mobile-games
434. Inset simetris container (scan 20 Des 2026 11:51 WIB): padding
    dalam container berbackground (panel, tombol, badge, wadah ikon)
    kiri=kanan dan atas=bawah terukur dari bounds, kecuali asimetri
    optik yang disengaja dan tercatat. Konten menempel satu sisi
    tanpa alasan = GAGAL. Sumber:
    https://raw.githubusercontent.com/Tencent/libpag/HEAD/.codebuddy/skills/pagx/references/checklist.md
435. Semantik ikon ambigu (scan 20 Des 2026 11:51 WIB): ikon diuji
    tanpa label — bentuknya tidak boleh terbaca sebagai ikon umum
    lain (mis. ikon quest terbaca ikon setting); ikon yang hanya
    benar sesudah membaca labelnya = GAGAL. Melengkapi gerbang 66
    (siluet). Sumber:
    https://raw.githubusercontent.com/Tencent/libpag/HEAD/.codebuddy/skills/pagx/references/checklist.md
436. Audit background MENYELURUH, bukan kategori yang dikritik saja
    (perintah Zulfan 20 Des 2026 11:57 WIB "Jgan cma chapter
    doang, menyeluruh"): tiap kritik shadow/ring/overlay terbakar,
    audit contact sheet SEMUA kategori background — stagebg chapter,
    scene-bg, lobby background, battle background/floor, spire,
    district, crown/vault/map, splash/ult-splash, skin preview,
    cardbg hero, cutscene background — dan perbaiki semua yang kena
    dalam build yang sama. Termasuk background flat gradien + ring
    konsentris/spike vektor terbakar (cardbg 90/200 scan901) dan
    ring lingkaran di lantai battle-bg: itu overlay, bukan lukisan.
    Satu kategori belum diaudit = GAGAL, jangan klaim menyeluruh.
437. Figur battle tegak tidak penceng + ringan (kritik Zulfan 20 Des
    2026 12:01 WIB "figur hero kok penceng2 pas di battle? trus berat
    bget lgi"): amplitudo skeletal idle wajib sangat kecil (pose
    scale idle <=0,3 dari clip asal, aksi <=0,6) supaya badan/kepala/
    lengan tidak miring-melengkung terus; QC screenshot battle idle
    + video clip semua mode, figur lurus proporsional kaki napak.
    Filter skeletal per unit = 1 pass render target: mode ringan HP
    lemah filter hanya unit beraksi + giliran kini (maks ~2 pass),
    unit idle figur utuh tegak, update uniform di-throttle, resolusi
    render TIDAK diturunkan. FPS headless bukan bukti realme C53.
438. Overlay bertumpuk LIFO + fokus kembali (scan 20 Des 2026
    12:51 WIB): popup/panel bertumpuk ditutup satu lapis dari yang
    teratas (tombol tutup, Back, Escape), tidak pernah menutup
    semua lapis sekaligus; sesudah lapis atas tutup, fokus/kontrol
    kembali ke elemen pemicu di lapis bawah, bukan hilang ke
    background. Diuji tumpukan 3 lapis (shop → detail item →
    konfirmasi) di layar HP terkecil. Sumber:
    https://www.goozz.io/docs/game-ui/
439. Buyback terlihat, bukan hilang diam (scan 20 Des 2026 12:51
    WIB): item yang baru dijual/dibongkar tampil di tab beli
    kembali dengan ikon, nama, harga tebus, dan sisa waktu yang
    sama persis dengan transaksi aslinya; item yang sudah lewat
    batas hilang dari daftar, bukan tampil tapi tidak bisa
    ditebus. Harga/sisa waktu beda dari transaksi = GAGAL.
    Sumber: https://forums.unrealengine.com/t/nexa-visuals-fieldward-fantasy-rpg-ui-kit-27-working-screens-for-unity/2881461
440. Rencana vs terpasang beda visual tegas (scan 20 Des 2026
    12:51 WIB): node talent/gear dalam mode rencana tampil beda
    jelas dari yang sudah terpasang (warna/arsir/label "Rencana"),
    garis prasyarat rencana tidak menyamar sebagai garis aktif;
    pemain harus bisa membedakan dalam sekali pandang tanpa
    membaca teks kecil. Sumber:
    https://forums.unrealengine.com/t/nexa-visuals-fieldward-fantasy-rpg-ui-kit-27-working-screens-for-unity/2881461
441. Achievement tersembunyi tidak bocor (scan 20 Des 2026 12:51
    WIB): achievement/perbuatan tersembunyi tampil sebagai siluet
    + petunjuk samar, syarat persis dan hadiah spesifik tidak
    terbaca dari ikon, nama file, tooltip, atau teks terpotong;
    sesudah terbuka, nama+syarat tampil utuh. Bocor lewat tooltip/
    alt-text = GAGAL. Sumber:
    https://forums.unrealengine.com/t/nexa-visuals-fieldward-fantasy-rpg-ui-kit-27-working-screens-for-unity/2881461
442. Stress teks lokalisasi +30% (scan 20 Des 2026 13:51 WIB):
    semua tombol, judul popup, nama item shop, deskripsi quest, dan
    pesan error diuji dengan teks 30% lebih panjang dari Inggris
    (nama hero/skill/item terpanjang asli) di HP terkecil; teks tidak
    keluar tombol, tidak menimpa ikon, tidak terpotong tanpa cara
    lihat penuh. Sumber:
    https://dev.to/hano/5-reasons-your-unity-mobile-ui-breaks-across-devices-5a94
443. Pusat battle bebas panel permanen (scan 20 Des 2026 13:51 WIB):
    tengah layar battle hanya figur + efek; HUD permanen di zona tepi
    berkelompok per sudut, info sekunder muncul saat berubah lalu
    reda. Panel permanen menutupi figur/target di tengah = GAGAL.
    Sumber: https://www.lacnova.com/articles/game-ui-design-for-small-screens
444. Rarity bukan warna saja (scan 20 Des 2026 13:51 WIB): tiap
    rarity N/R/SR/SSR/UR punya penanda kedua yang terbaca di HP —
    jumlah pip/bintang, bobot/gaya bingkai, atau label teks — dan
    screenshot grayscale bag/summon/roster tetap bisa membedakan
    rarity + elemen tanpa warna. Sumber:
    https://uipeeps.com/resources/game-color-contrast
445. Stress nilai terpanjang (scan 20 Des 2026 13:51 WIB): layout
    diuji level maksimum, gold/diamond 7 digit, energy 150/150,
    timer terpanjang, nama terpanjang; angka tabular, slot lebar
    tetap, tidak ada elemen bergeser/melompat saat nilai berubah.
    Sumber: https://skillmd.com/skills/felixarvid2/mobile-portrait-game-ui

## Repo QC GitHub dipakai semua (perintah Zulfan 20 Des 2026 14:05 WIB "Pakai aj semua")

Disaring + diuji nyata 20 Des 2026 di `~/workspace/qc-tools-2026-12-20/`
(RESULTS.md + skrip + fixture screenshot Hollow scan902 915x412; baseline
vs regresi buatan kotak merah/elips kuning). Install pin versi persis,
`--ignore-scripts`, folder terpisah, tanpa curl|bash/script install repo.
Berlaku semua game Zulfan, bukan Hollow saja.

446. Stack diff tiga lapis wajib jalan, bukan dibaca: (1) Playwright
    (microsoft/playwright, Apache-2.0, pin 1.66.1) screenshot HP
    landscape + console/request error; (2) pixelmatch (mapbox, ISC,
    pin 8.0.0) hitung piksel beda + diff PNG tiap layar kunci vs
    baseline versi terbaik; (3) satu framework snapshot yang
    menggagalkan build: jest-image-snapshot (Apache-2.0, pin 6.5.2,
    threshold persen tertulis) ATAU BackstopJS (MIT, pin 6.3.25,
    engine playwright, misMatchThreshold tertulis, report CI/xunit).
    Bukti uji: identik 0 piksel/0,00%, regresi buatan 7,032%
    (26.510/376.980 piksel) gagal di pixelmatch, jest, dan Backstop.
    Baseline tidak pernah auto-update (gerbang 38): approve/update
    snapshot hanya sesudah mata melihat diff + alasan dicatat.
447. Resemble.js pembanding kedua, bukan penentu tunggal (MIT, pin
    5.0.0; repo terakhir push Feb 2024): mismatch persen
    ignoreAntialiasing dijalankan di browser via Playwright (Node
    butuh canvas native — jangan rebuild/install script demi ini).
    Bukti: identik 0,00%, regresi buatan 3,05%. Angka Resemble dan
    pixelmatch beda metode; yang jadi gerbang adalah threshold
    tertulis lapis 446, Resemble untuk cross-check area beda.
448. Visual Regression Tracker bersyarat server (Apache-2.0, agent
    pin 6.0.0): client Playwright terbukti jalan, tapi server resmi
    docker-compose (ui+api+migration+postgres) dan VM ini tanpa
    Docker — start() ECONNREFUSED tercatat jujur. Dilarang
    menjalankan vrt-install.sh. Sampai Docker/server tersedia,
    review baseline = report Backstop + folder diff bertanggal;
    jangan klaim VRT jalan. Bila server ada: apiKey dari kartu aman/
    env, bukan contoh README, proyek per game, branch baseline jelas.
449. IQA-PyTorch/pyiqa DILARANG di gate rilis komersial: lisensi
    PolyForm Noncommercial 1.0.0 (wheel 0.1.17 dicek, tidak
    diinstall) + torch/transformers/bitsandbytes berat tanpa GPU.
    Skor kualitas gambar gate tetap scikit-image SSIM/sharpness/
    colorfulness/edge-halo yang sudah terbukti. pyiqa hanya riset
    non-komersial terpisah bila Zulfan minta, hasilnya tidak pernah
    jadi syarat LOLOS game yang dijual/dimonetisasi.
450. Rencana QA per fitur sebelum build (pola qa-plan Claude-Code-
    Game-Studios, MIT, diambil polanya bukan disalin): tiap fitur/
    layar baru diklasifikasi jenisnya (Logic/Integration/Visual-UI/
    Config-Data) + acceptance criteria tertulis sebelum kode;
    kriteria itulah baris matriks audit. Fitur tanpa kriteria
    tertulis = BELUM-LOLOS walau screenshot terlihat bagus.
451. Bukti tes terstruktur + sign-off (pola test-evidence): tiap
    laporan QC menyebut apa yang dites, hasil per acceptance
    criteria, screenshot/video, kondisi tes (state save awal,
    viewport/perangkat, FPS terukur), observasi, dan sign-off
    LOLOS/GAGAL per item. Laporan tanpa kondisi tes = bukti tidak
    sah (melengkapi gerbang 305/421).
452. Flake dikarantina, bukan dimaafkan (pola test-flakiness):
    screenshot/test yang kadang gagal dicatat di daftar karantina
    dengan hitungan gagal/total run dan diagnosis (animasi belum
    settle, font/aset async, RNG, timer) lalu diperbaiki
    determinismenya (gerbang 38/276/384/385). "Probably flaky"
    tanpa data = GAGAL proses; test karantina tidak dihitung LOLOS.
453. Standar tes + regresi wajib (pola test-standards/soak/bug):
    nama tes menyebut skenario+hasil, arrange/act/assert jelas,
    fixture data tetap (bukan state bersama berubah), tes performa
    menyebut threshold angka dan gagal bila lewat, tiap bug fix
    wajib regression test/screenshot yang akan menangkap bug itu,
    soak session panjang untuk leak/thermal (gerbang 53/56), bug
    report berisi langkah reproduksi + bukti + severity dan
    triage sebelum fix. Bug ditutup tanpa regression proof = GAGAL.
454. Urutan frame gerak berurutan (scan 20 Des 2026 14:51 WIB): video
    battle/lobby diperiksa sebagai rangkaian frame berurutan (±0,6 dtk),
    bukan frame bagus pilihan — figur stuck pose sama saat harus bergerak,
    teleport/jitter posisi, attack tanpa efek/damage sinkron, kamera
    lompat/clip, dan objek menembus lantai/dinding = GAGAL. Melengkapi
    gerbang 272 (foot-slide) dan 273 (siluet pose kunci). Sumber:
    https://archive.frozenlogic.org/tape-6/articles/laminitises.txt
455. Achievement retroaktif + ETA perbaikan (scan 20 Des 2026, Limbus
    17 Des): achievement/quest yang syaratnya sudah terpenuhi sebelum
    bug diperbaiki wajib ter-clear retroaktif dari data yang ada, bukan
    memaksa pemain mengulang; bug yang belum bisa diperbaiki di satu
    platform diumumkan dengan ETA tanggal perbaikan, bukan diam.
    Sumber: https://xpgained.co.uk/patch-notes/limbus-company-schemacraft-fixes-dec-2026
456. Matriks interaksi shield/status (scan 20 Des 2026, Limbus 17 Des):
    damage status (bleed/burn/rupture), fixed damage, shield/barrier,
    HP gating, dan modifier damage taken/negation diuji sebagai matriks
    kombinasi tertulis — tiap sel hasilnya sesuai aturan yang dinyatakan
    ke pemain. Interaksi yang hanya benar untuk serangan skill biasa
    tetapi salah untuk damage status = GAGAL. Sumber:
    https://xpgained.co.uk/patch-notes/limbus-company-schemacraft-fixes-dec-2026
457. Layar kosong sesudah transaksi (scan 20 Des 2026, Epic Seven
    16 Des): sesudah beli/klaim, tiap kategori shop/bag dibuka lagi dan
    di-screenshot — kategori yang jadi blank screen sesudah pembelian
    (kasus Genesis Stone) = GAGAL, walau layar sebelum beli normal.
    State sesudah transaksi adalah layar yang wajib QC, bukan hanya
    sebelum. Sumber: https://epic7tools.dev/updates/
