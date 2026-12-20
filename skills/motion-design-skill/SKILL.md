# Desain Gerak

## Kapan skill ini dipakai

- Pakai skill ini saat membuat animasi UI seperti tombol, kartu, modal, dan transisi halaman.

- Pakai skill ini saat merancang micro-interaction dan animasi umpan balik seperti loading, sukses, dan error.

- Pakai skill ini saat menyusun animasi yang dipicu scroll atau progres dan saat membangun identitas gerak sebuah brand.

- Pakai skill ini saat mengoreografi beberapa elemen sekaligus dan saat meninjau kode animasi yang terasa kaku atau datar.

- Terapkan prinsip di sini ke motion graphics video juga karena timing, easing, dan koreografi tidak terikat pada satu sistem animasi.

## Tentukan emosi dan kepribadian gerak dulu

- Tentukan emosi target sebelum memilih properti apa pun karena emosi menentukan easing, timing, dan amplitudo.

- Susun setiap animasi sebagai cerita mikro dengan setup 20 sampai 30 persen, aksi 30 sampai 40 persen, dan resolusi 30 sampai 40 persen.

- Bangun tiga lapis gerak dalam setiap animasi yaitu primary sebagai aksi utama, secondary sebagai kekayaan pendukung, dan ambient sebagai kehidupan latar.

- Beri secondary amplitudo 30 sampai 50 persen dari primary dan mulai 50 sampai 100 ms setelah primary dengan easing yang berbeda.

- Jaga ambient tetap halus dengan amplitudo 10 sampai 20 persen dan gerak lambat yang tidak menuntut perhatian.

- Pilih satu archetype kepribadian gerak per proyek dan terapkan secara konsisten di seluruh adegan.

- Pakai Playful untuk nuansa fun dengan durasi 150 sampai 300 ms, easing ease-out-back, dan overshoot 10 sampai 20 persen.

- Pakai Premium untuk nuansa elegan dengan durasi 350 sampai 600 ms, kurva cubic-bezier(0.4, 0, 0.2, 1), dan tanpa overshoot.

- Pakai Corporate untuk nuansa profesional dengan durasi 200 sampai 400 ms, kurva cubic-bezier(0.2, 0, 0, 1), dan overshoot 0 sampai 3 persen.

- Pakai Energetic untuk nuansa dinamis dengan durasi 100 sampai 250 ms, easing ease-out-expo, dan overshoot 15 sampai 30 persen.

- Tetapkan identitas gerak brand lewat tiga konstanta yaitu satu signature easing untuk 80 persen animasi, palet tiga durasi cepat standar dan lambat, serta satu pola entrance yang konsisten.

- Terjemahkan emosi ke gerak dengan peta ini yaitu joy memakai ease-out-back 200 sampai 400 ms di jalur melengkung ke atas dan calm memakai sine ease-in-out 500 sampai 1000 ms di jalur lembut.

- Terjemahkan urgency dengan ease-out 100 sampai 200 ms di garis lurus, sadness dengan cubic ease-in-out 600 sampai 1200 ms di kurva menurun, dan surprise dengan ease-out-expo 150 sampai 300 ms yang mengembang radial.

- Terjemahkan elegance dengan kurva (0.4, 0, 0.2, 1) selama 400 sampai 700 ms di busur panjang dan playfulness dengan ease-out-back 200 sampai 350 ms di jalur melengkung yang tidak beraturan.

- Baca jalur gerak sebagai bahasa emosi karena sudut tajam terasa tegang, kurva terasa ramah, spiral terasa whimsical, diagonal terasa bertujuan, vertikal terasa tumbuh atau berat, dan horizontal terasa progres.

## Atur durasi dan easing

- Pakai durasi 80 sampai 120 ms untuk tooltip dan micro-feedback agar terasa instan.

- Pakai durasi 120 sampai 180 ms untuk tombol dan toggle serta 150 sampai 250 ms untuk transisi ikon.

- Pakai durasi 200 sampai 350 ms untuk kartu masuk dan keluar serta 300 sampai 400 ms untuk modal dan dialog.

- Pakai durasi 400 sampai 600 ms untuk transisi halaman dan 600 sampai 1200 ms untuk reveal yang dramatis.

- Skalakan durasi dengan jarak tempuh karena 100 px adalah basis, 200 px memakai 1.3 kali, dan 400 px memakai 1.6 kali.

- Buat entrance 30 sampai 50 persen lebih panjang dari exit karena pengguna lebih peduli pada apa yang muncul.

- Jaga latensi umpan balik interaktif di bawah 100 ms untuk hover, di bawah 150 ms untuk press, dan 200 sampai 300 ms untuk release dan settle.

- Pakai error shake 300 sampai 400 ms dengan 2 sampai 3 osilasi dan tanpa overshoot agar error terasa tegas.

- Pilih easing berdasarkan arah karena entrance memakai ease-out, exit memakai ease-in, gerak di layar memakai ease-in-out, dan loop ambient memakai sine ease-in-out.

- Pakai easing linear hanya untuk rotasi, progress bar, dan timer dan jangan pernah pakai linear untuk gerak spasial.

- Pakai kurva standar industri ini yaitu Material Design 3 (0.2, 0, 0, 1) untuk default, MD3 Emphasized (0.05, 0.7, 0.1, 1) untuk entrance, dan MD3 Accelerate (0.3, 0, 1, 1) untuk exit.

- Pakai Apple HIG (0.25, 0.1, 0.25, 1) untuk standar iOS dan kurva bounce settle (0.175, 0.885, 0.32, 1.275) untuk overshoot yang playful.

- Sesuaikan easing dengan material yang digambarkan karena karet elastis memakai durasi 0.8 kali dengan overshoot 15 sampai 25 persen sedangkan logam kaku memakai durasi 1.2 kali tanpa overshoot.

- Sesuaikan durasi dengan bobot elemen karena elemen berat seperti modal memakai 300 sampai 500 ms tanpa overshoot dan elemen ringan seperti tooltip memakai 80 sampai 200 ms dengan overshoot 5 sampai 15 persen.

- Pilih properti animasi dari tujuan geraknya karena entrance dan exit memakai position, emphasis memakai scale, perubahan state memakai opacity dan color, dan error memakai position shake.

- Batasi jumlah properti yang dianimasikan karena satu properti terasa langsung, dua properti terasa polished, dan tiga properti atau lebih berpotensi membebani penonton.

## Koreografi beberapa elemen

- Dahulukan elemen hero dengan perpindahan terbesar dan easing paling menarik perhatian lalu buat elemen pendukung lebih halus di setiap dimensi.

- Masukkan semua elemen dari arah yang sama karena arah masuk yang campur aduk terasa kacau.

- Imbangi gerak hero dengan counter-motion karena latar yang bergerak berlawanan arah pada 20 sampai 30 persen kecepatan hero membuat adegan terasa seimbang.

- Terapkan aturan sepertiga jarak karena tidak ada gerak yang menempuh lebih dari sepertiga layar tanpa keyframe perantara berupa perubahan arah, kecepatan, atau busur.

- Terapkan aturan sepertiga elemen karena bila ada tiga elemen atau lebih maka maksimal sepertiga saja yang bergerak aktif secara bersamaan.

- Susun stagger dengan total di bawah 500 ms yaitu micro cascade 20 sampai 40 ms antar elemen, standar 50 sampai 100 ms, dan dramatis 100 sampai 200 ms.

- Pakai easing yang sama untuk semua elemen yang di-stagger dan variasikan hanya waktu mulai bukan kurvanya.

- Beri jeda hening 100 sampai 200 ms setelah resolusi sebelum gerak baru dimulai agar penonton sempat bernapas.

- Bangun kedalaman lewat kecepatan karena foreground bergerak paling cepat dengan perpindahan penuh, midground setengahnya, dan background seperlima dengan kecepatan paling lambat.

## Terapkan prinsip animasi Disney untuk UI

- Tambahkan squash and stretch pada elemen yang fun dengan squash sekitar scale 1.2 horizontal dan 0.8 vertikal lalu jaga volume tetap konsisten saat bentuk berubah.

- Beri anticipation sebelum aksi besar berupa gerak kecil berlawanan arah selama 100 sampai 200 ms dengan besar 10 sampai 20 persen dari aksi utama.

- Terapkan staging dengan meredupkan elemen non-hero ke opacity 40 sampai 60 persen agar perhatian tertuju pada satu aksi utama per ketukan waktu.

- Tambahkan follow through dengan menunda elemen anak 50 sampai 150 ms di belakang elemen induk dan mengimbangi waktu berhenti sebesar 100 sampai 200 ms.

- Tambahkan busur pada jalur gerak dengan offset tegak lurus 10 sampai 20 px di titik tengah karena jalur lurus terasa mekanis.

- Tambahkan secondary action seperti bayangan yang tumbuh saat kartu masuk dengan amplitudo 30 sampai 50 persen dari primary dan mulai 50 sampai 100 ms setelahnya.

- Sesuaikan exaggeration dengan kepribadian karena Playful memakai 15 sampai 25 persen, Energetic memakai 20 sampai 30 persen, Corporate memakai 0 sampai 5 persen, dan Premium memakai 0 persen.

- Jaga appeal dengan kurva halus, timing yang memuaskan, dan konsistensi kepribadian di semua elemen karena gerak tersendat dan timing yang tidak konsisten membunuh appeal.

## Periksa kualitas dan aksesibilitas

- Periksa empat aturan kritis sebelum selesai yaitu jangan pakai easing linear untuk gerak spasial, jangan pakai opacity saja untuk perubahan state penting, jangan lewati aturan sepertiga layar, dan selalu sertakan tiga lapis gerak.

- Periksa kesesuaian durasi dengan jenis elemen dan arah easing karena entrance memakai ease-out dan exit memakai ease-in.

- Periksa konsistensi dengan memastikan interaksi yang sama selalu memakai animasi yang sama dan tetap enak ditonton pada penontonan ke-100.

- Latih selera gerak yang bagus lewat pengulangan dengan menonton hasil animasi berulang kali dan membandingkan beberapa versi sampai terasa tepat.

- Utamakan transform dan opacity untuk gerak utama karena keduanya memakai GPU dan jaga jumlah elemen beranimasi di bawah 20 per viewport.

- Targetkan 60 fps dengan logika animasi di bawah 10 ms per frame dan terima 30 fps hanya untuk ambient.

- Sediakan alternatif prefers-reduced-motion dengan mengubah slide entrance menjadi fade opacity saja, bounce menjadi ease-out sederhana, dan parallax menjadi posisi statis.

- Hormati reduced motion dengan memangkas durasi setengah atau lebih, menghapus easing spring, dan tidak pernah memutar loop otomatis.

- Hindari pemicu vestibular seperti zoom skala besar, transisi posisi selebar layar penuh, elemen berputar di atas 100 px, parallax lebih dari dua lapis, dan perubahan arah yang cepat.

- Jangan sampaikan informasi penting hanya lewat gerak dan sediakan kontrol jeda untuk animasi yang lebih panjang dari 5 detik.

- Kurangi intensitas gerak 10 sampai 20 persen dalam dark mode karena warna terang di latar gelap terasa lebih kuat dan hindari kilatan putih murni.

## Jebakan yang perlu dihindari

- Perbaiki animasi yang terasa robotik dengan mengganti easing linear menjadi ease-out dan menambahkan busur 10 sampai 20 px di titik tengah jalur.

- Perbaiki animasi yang terasa lambat dengan memeriksa tabel durasi dan mengganti ease-in-out menjadi ease-out karena ease-out terasa lebih cepat.

- Perbaiki animasi yang terasa murahan atau datar dengan menambahkan secondary dan ambient karena animasi primary saja selalu terasa kosong.

- Perbaiki adegan yang terlalu mengganggu dengan menerapkan aturan sepertiga dan mengurangi amplitudo sampai hanya satu hero yang bergerak dalam satu momen.

- Perbaiki animasi tanpa kepribadian dengan menerapkan signature easing archetype secara konsisten dan memilih satu archetype untuk 90 persen adegan.

- Perbaiki rasa yang tidak konsisten dengan menstandarkan easing dan durasi per jenis gerak serta satu arah masuk yang sama di semua tempat.

- Perbaiki frame yang drop dengan mengganti animasi width, height, dan margin menjadi transform serta menyebar beban lewat stagger.

- Hindari kesalahan khas Playful yaitu overshoot di atas 25 persen yang terlihat rusak dan bounce pada semua hal yang membuat gerak pendek terasa glitchy.

- Hindari kesalahan khas Premium yaitu gerak yang terlalu halus sampai tidak terlihat dan terlalu lambat sampai terasa menunggu.

- Hindari kesalahan khas Energetic yaitu memakai intensitas maksimal di semua tempat sehingga tidak ada yang menonjol dan tidak ada fase settle sehingga adegan terasa kacau.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Motion Design Skill](https://github.com/LottieFiles/motion-design-skill) sebagai sumber prinsip, tabel timing dan easing, pola animasi, dan checklist kualitas.

- [Creator MCP](https://docs.lottiefiles.com/en/creator-mcp) sebagai jalur ekspor file render MP4, GIF, WebM, dotLottie, atau Lottie JSON bila pengguna memintanya.
