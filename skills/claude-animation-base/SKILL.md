# Animasi Kartun Lukis Tangan dengan Claude Animation Base

## Kapan memakai skill ini

- Pakai skill ini saat kamu diminta membuat video kartun pendek bergaya lukis tangan dari kode, dengan karakter Clawd atau karakter baru yang digambar dengan cara yang sama.

- Pakai skill ini untuk video berdurasi pendek, umumnya di bawah satu menit, yang memakai p5.js dan p5.brush sebagai mesin gambarnya.

- Jangan pakai skill ini untuk video live action, motion grafis korporat, atau animasi 3D, karena kit ini hanya dirancang untuk kartun 2D datar bergaya cat tangan.

- Buka repo sumber di https://github.com/JohnHeibel/ClaudeAnimationBase saat kamu butuh panduan lengkap atau contoh kode terbaru.

## Siapkan proyek

- Siapkan Node.js, Google Chrome, dan ffmpeg sebelum merender apa pun.

- Unduh repo sebagai tarball dari https://codeload.github.com/JohnHeibel/ClaudeAnimationBase/tar.gz/refs/heads/main lalu ekstrak isinya ke folder kerja kamu.

- Jalankan `npm install` di folder proyek untuk memasang p5.js, p5.brush, dan puppeteer-core.

- Uji instalasi dengan merender demo bawaan lewat `node render.mjs --clip --out=out/video.mp4`.

- Buka `studio.html` di Chrome untuk menggeser waktu video dan melihat hasilnya sebelum merender penuh.

- Tambahkan `?loop=emotions` atau `?loop=views` pada alamat `studio.html` untuk melihat lembar model berisi 31 emosi dan lima tampilan kunci Clawd.

- Tambahkan `?t=2.5` pada alamat `studio.html` untuk melompat ke detik 2.5.

- Beri tahu Chrome yang tidak berada di lokasi standar lewat flag `--chrome=` atau variabel lingkungan `CHROME_PATH`.

- Tambahkan flag `--soft-gl` di Linux tanpa GPU agar WebGL dirender lewat perangkat lunak.

- Tambahkan flag `--gpu-angle=gl-egl` atau `--gpu-angle=vulkan` di mesin Linux headless dengan GPU NVIDIA, dan jalankan `node gpu_probe.mjs <chrome path>` untuk melihat renderer yang dipakai tiap kombinasi flag.

## Buat storyboard dulu

- Tulis file `STORYBOARD.md` sebelum menulis kode adegan apa pun.

- Tulis satu kalimat logline dengan pola Clawd menginginkan sesuatu, tetapi ada halangan, sehingga terjadi sesuatu.

- Tulis dunia video, yaitu latar, palet warna kecil, cahaya, dan cara warna berubah sepanjang video.

- Tulis motif yang berulang dan terbayar di akhir, serta kunci emosi Clawd di seluruh video, bukan per adegan.

- Tulis tiap shot dengan waktu mulai dan selesai, transisi masuk, yang terlihat, peristiwa yang terjadi, reaksi Clawd, dan gerakan kamera.

- Tulis daftar read untuk tiap shot, yaitu hal yang harus dipahami penonton secara berurutan, lengkap dengan waktu mulai dan selesai tiap read.

- Beri tiap read waktu yang cukup untuk ditemukan mata, dipahami, dan diresapi sebelum read berikutnya dimulai.

- Periksa storyboard dengan lima pertanyaan, yaitu adakah peristiwa di tiap shot, adakah transisi di tiap sambungan, adakah teks di mana pun, apakah tiap read punya waktu mendarat, dan apakah akhir video menggema dengan pembukanya.

- Tunjukkan storyboard kepada user dan minta tanggapannya sebelum kamu membangun adegan.

## Bangun adegan

- Atur `duration` dan `bpm` di `src/config.js`.

- Buat satu file adegan baru di `src/scenes/`, bungkus isinya dalam IIFE, dan akhiri dengan pemanggilan `shots`.

- Ganti tag script `demo.js` di `studio.html` dengan file adegan kamu.

- Bangun dan periksa satu shot dalam satu waktu, sesuai urutan cerita.

- Blok pose kunci tiap shot dulu dan periksa sebagai still sebelum menambahkan gerakan di antaranya.

- Gambar semua hal lewat `paint` dan `inkLine` dari p5.brush.

- Jangan pakai bentuk p5 polos seperti `rect`, `ellipse`, atau `fill`, karena hasilnya terlihat seperti Flash tahun 2000an.

- Jaga semua hal tetap datar 2D dan jangan memutar apa pun dalam 3D, karena Clawd berputar lewat tampilan kunci yang digambar, yaitu depan, tiga perempat, samping, tiga perempat belakang, dan belakang.

- Putar Clawd lewat `turn` dan pilih satu arah hadap lewat `spinView`.

- Ubah suasana wajah hanya lewat `emotions` agar tiap perubahan melewati antisipasi, kedipan, dan take, dan jangan menukar mata atau mulut langsung antar frame.

- Pilih satu emosi lewat `feel` dan gabungkan hasilnya ke pemanggilan `clawd` dengan spread, lalu tambahkan pose setelah emosi agar pose menang bila keduanya menggerakkan bidang yang sama.

- Jaga ukuran Clawd tetap besar, yaitu unit 20 sampai 28 untuk medium shot, 40 sampai 70 untuk close-up, dan 90 ke atas hanya untuk extreme close-up pada mata.

- Beri tiap shot satu peristiwa yang mengubah keadaan dari frame pertama ke frame terakhir, karena Clawd yang hanya berdiri dan tersenyum bukan sebuah shot.

- Beri tiap shot satu aksi fokus dengan siluet yang jelas, dan jangan biarkan hal lain berebut perhatian di saat yang sama.

- Susun sebab lalu reaksi secara berurutan, karena reaksi sering menjadi bagian terlucu dan butuh waktunya sendiri.

- Selesaikan tiap hal yang kamu siapkan di dalam shot yang sama atau shot berikutnya.

- Beri transisi di tiap sambungan, yaitu masuk ke shot pertama, antar tiap pasangan shot, dan keluar dari shot terakhir.

- Pilih transisi yang cocok dengan cerita, seperti `brushWipe`, `iris`, `irisShape`, sapuan cepat dengan smear, match cut, cut di tengah aksi, gerakan kamera yang berlanjut, atau fade dari kertas atau hitam.

- Pakai cut polos hanya saat cut terjadi di tengah aksi atau sebagai smash cut yang disengaja.

- Jaga agar tidak ada yang pernah diam, karena tiap emosi punya gerakan idle sendiri, kamera selalu melayang atau mendorong, dan garis gambar selalu mendidih.

- Kunci semua gerakan pada ketukan lewat `PROJECT.bpm`, dan letakkan pukulan penting pada ketukan dengan `pulse` atau `beatN`.

- Hindari teks di layar dalam bentuk apa pun, termasuk caption, judul, label, tanda, dan balon kata berisi kata.

- Tunjukkan reaksi Clawd lewat tanda yang digambar seperti tanda seru, tanda tanya, keringat, hati, bohlam, atau awan hujan, bukan lewat huruf.

- Pakai `letter` hanya bila sebuah kata benar-benar dibutuhkan, batasi satu atau dua kata, dan pakai sekali saja.

- Pakai palet yang lembut tanpa hitam murni atau putih murni, dan pakai `PAL.ink` untuk hitam serta `PAL.cream` atau `PAL.paper` untuk putih.

- Pakai `glow` untuk apa pun yang bersinar, karena cat kuning yang dilapis di atas biru akan berubah hijau bila kamu melukisnya sebagai cat biasa.

- Beri tiap elemen garisnya sendiri lewat `boilSeed` agar benda yang diam tidak ikut bergetar setiap frame hanya karena benda lain di depannya bergerak.

- Pakai `hash` untuk nilai yang harus tetap sama antar frame, seperti posisi bintang atau tinggi jambul.

- Hitung tiap frame murni dari waktu `t` dalam bentuk tertutup, tanpa state antar frame, tanpa counter, dan tanpa `Math.random`.

- Jaga biaya render tetap rendah dengan menargetkan paling lambat 1.5 detik per frame, karena ratusan bentuk dan goresan masih aman sedangkan ribuan tidak.

- Hindari fill watercolour di mesin tanpa GPU karena render bisa memakan waktu beberapa detik per frame, dan ganti fill itu dengan wash datar bila perlu.

- Jangan menyalin cerita demo `src/scenes/demo.js`, karena demo itu hanya satu contoh yang menunjukkan kit bekerja, bukan cetakan untuk video kamu.

## Periksa hasil render

- Render contact sheet seluruh video untuk melihat bentuk keseluruhan dari frame pertama, tengah, dan terakhir tiap shot.

- Render strip berisi semua frame dari satu momen untuk memeriksa gerakan seperti putaran, take, lompatan, lemparan, dan transisi.

- Render crop resolusi penuh untuk memeriksa detail wajah, tangan, titik sentuh, dan cahaya.

- Render crop yang mengikuti satu titik dunia lewat `--crop-at` untuk memeriksa kaki atau properti pada shot yang kameranya bergerak.

- Buka tiap gambar hasil render dan lihat langsung, jangan menilai gerakan hanya dari membaca kode.

- Periksa apakah peristiwa tiap shot jelas hanya dari sheetnya, apakah Clawd cukup besar, dan apakah Clawd terpisah jelas dari latar.

- Periksa timing dengan membaca sheet tiap shot langkah 0.1 sampai 0.15 detik secara berurutan, lalu hitung berapa frame yang didapat tiap read karena 24 frame sama dengan satu detik.

- Periksa apakah tiap gerakan punya antisipasi dan follow-through, apakah ada pop atau lompatan antar frame, dan apakah bagian tubuh bergerak di waktu yang berbeda atau semuanya serentak.

- Periksa apakah garis benda diam ikut berubah tiap frame di dalam strip, karena itu tandanya elemen tersebut butuh `boilSeed` sendiri.

- Periksa titik sentuh, yaitu apakah kaki menyentuh tanah, apakah benda yang dipegang menyentuh ujung lengan, dan apakah benda yang dilempar berangkat dari tangan.

- Periksa 0.5 detik pertama dan terakhir tiap shot beserta tiap sambungan untuk memastikan transisi membuka dan menutup shot.

- Perbaiki apa yang kamu temukan lalu lihat lagi, dan anggarkan minimal satu sheet per shot, satu strip per gerakan kunci dan transisi, serta satu crop per wajah yang membawa cerita.

## Render video akhir

- Render seluruh video langsung ke MP4 lewat `node render.mjs --clip --out=out/video.mp4`.

- Render frame JPEG paralel dan bisa dilanjutkan lewat `node render.mjs --frames --workers=4` lalu encode lewat `node render.mjs --encode --out=out/video.mp4`.

- Batasi render ke sebagian waktu dengan `--range=0:4` bila kamu hanya butuh potongan tertentu.

- Render loop mandiri seperti lembar emosi ke PNG lewat `node render.mjs --loop=emotions --png --out=out/loop_emotions`.

- Ambil still resolusi penuh pada waktu tertentu lewat `node render.mjs --stills=1.2,3.4 --out=out/stills`.

- Ubah frame rate dengan `--fps=24` bila video kamu butuh kecepatan frame yang berbeda.

- Selaraskan musik dengan mengatur `bpm` ke tempo lagu dan `offset` ke waktu downbeat pertama dalam detik di `src/config.js`.

- Simpan file audio di `assets/` lalu atur `PROJECT.audio` atau beri flag `--audio=` agar audio ikut dimux saat `--clip` dan `--encode` berjalan.

- Pahami bahwa lirik bukan teks, jadi jangan menulis kata di layar dan perankan arti tiap baris lirik lewat aksi Clawd.

## Review rasa

- Tonton hasil render dari awal sampai akhir tanpa jeda, seperti penonton yang melihatnya pertama kali.

- Periksa frame satu per satu pada momen penting dan tanyakan apakah ada frame yang terasa janggal atau plenger, lalu perbaiki pose atau timing pada frame itu.

- Periksa apakah voice over masih jelas di atas musik bila video memakai voice over, dan turunkan musik atau geser jeda bicara bila suara tertutup.

- Periksa apakah tiap lelucon mendarat, yaitu apakah setupnya terlihat jelas, apakah reaksinya diberi waktu, dan apakah punchline tidak tertutup gerakan lain.

- Periksa apakah emosi Clawd terbaca tanpa teks, apakah transisinya terasa menyambung, dan apakah akhirnya menggema dengan pembukanya.

- Pahami bahwa skill ini hanya alat, dan selera yang bagus dilatih lewat pengulangan dan latihan terus, jadi simpan catatan tentang apa yang berhasil dan apa yang gagal di tiap video untuk dipakai pada video berikutnya.

## Jebakan yang sering terjadi

- Jangan menumpuk peristiwa di atas satu sama lain, karena penonton hanya melihat satu hal dalam satu waktu.

- Jangan menggerakkan semua bagian tubuh pada kurva yang sama dan di waktu yang sama, karena hasilnya terlihat mekanis.

- Jangan membiarkan kedua lengan atau beberapa karakter bergerak serempak, karena kode menyalin nilai dan twinning membuat gerakan terlihat palsu.

- Jangan memakai gerakan linear polos, dan jalankan progres gerakan lewat easing seperti `ease`, `easeIn`, `easeOut`, atau `backOut`.

- Jangan membuat pose dan take yang terlalu malu-malu, karena hal yang halus tidak terbaca dalam kartun pendek.

- Jangan membiarkan Clawd kecil di lanskap yang besar sepanjang video, karena penonton kehilangan wajah yang membawa cerita.

- Jangan memakai gradien digital atau cahaya digital di tengah cat, dan tetap pakai `paint`, `inkLine`, dan `glow`.

- Jangan membiarkan properti melayang di dekat tangan, dan periksa titik sentuhnya dengan crop.

- Jangan membuat tiap shot menjadi dunia yang berbeda tanpa penghubung, dan jaga palet, latar, arah layar, dan properti tetap berlanjut antar shot.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
