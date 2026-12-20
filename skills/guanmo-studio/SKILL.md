# Guanmo Studio

## Kapan memakai skill ini

- Gunakan skill ini saat pengguna meminta video promo pendek bergaya kartu 3D dari proyek, produk, atau karya mereka.

- Gunakan skill ini saat pengguna menyebut Guanmo Studio atau template Card Carousel.

- Jangan gunakan skill ini untuk video vertikal, video berdurasi lain, atau gaya animasi lain karena template ini hanya mendukung satu format.

- Tanyakan proyek dan materi pengguna sebelum mulai bila ia belum memberi tautan proyek, gambar, atau teks.

## Siapkan lingkungan

- Siapkan Node.js 22 atau lebih baru, Python 3.10 atau lebih baru, dan FFmpeg beserta ffprobe.

- Unduh repo dari https://github.com/guanmo-ai/guanmo-studio dan masuk ke direktori repo.

- Jalankan `npm ci` sekali untuk memasang dependensi.

- Jalankan `npm run setup` untuk membuat Python environment milik repo dan mengunduh Chromium yang cocok.

- Jalankan `npm run doctor -- --render --probe` dan lanjutkan hanya bila semua pemeriksaan lolos.

- Bila WebGL2 gagal, set `STUDIO_GL=software` lalu ulangi diagnosis dan render.

- Bila memakai Linux, tambahkan `--with-deps` pada setup untuk melengkapi pustaka sistem browser.

## Buat proyek baru

- Salin `examples/styled-starter` ke `examples/<nama-proyek>` baru dengan huruf kecil, angka, dan strip.

- Jangan pernah menimpa contoh bawaan, direktori build, atau direktori renders yang sudah ada.

- Edit hanya konfigurasi dan aset di dalam direktori proyek baru dan jangan ubah kode template.

- Uji alur sekali dengan contoh demo lewat `npm run update -- studio-demo --final` bila ini pertama kalinya kamu memakai repo ini.

## Isi konfigurasi kartu

- Buka `config.json` di direktori proyek baru dan ganti semua nama, angka, tautan, dan kredit pembuat dengan milik proyek pengguna.

- Tulis `brand.wordmark` dengan nama proyek dan `brand.tagline` dengan satu kalimat pengenal.

- Isi `cards` dengan 7 sampai 31 kartu dan tulis `title` plus `sub` untuk tiap kartu.

- Pilih 6 kartu paling berbeda gambarnya sebagai `featured` dan 1 kartu sebagai `hero`.

- Pastikan `hero` tidak sama dengan kartu mana pun di `featured`.

- Pakai gambar asli proyek bila tersedia dan tulis `"front": "image"` bersama `"image"` untuk tiap kartu bergambar.

- Tulis jalur gambar relatif terhadap direktori konfigurasi dan letakkan file gambar di dalam `assets` proyek.

- Pakai `"fit": "contain"` untuk poster, gambar vertikal, atau tangkapan layar yang teks pentingnya tidak boleh terpotong.

- Catat sumber tiap gambar di `SOURCE.md` dan jangan memakai gambar yang hak pakainya tidak jelas.

- Jangan mengarang angka atau klaim dan pakai hanya fakta yang didukung materi proyek.

- Jaga teks tetap pendek karena tiap baris tidak dibungkus dan teks yang terlalu lebar akan diperkecil otomatis.

- Batasi `hook.title` sampai 4 karakter CJK atau 7 karakter Latin per baris dan maksimal 2 baris.

- Tulis `end.url` tanpa `https://` dan isi `end.title` dengan nama proyek.

- Pilih latar lewat `background.preset` dari `assets/backgrounds/catalog.json` atau lewat `background.image` dengan gambar sendiri dan hapus field yang tidak dipakai.

- Atur `theme.stage` ke `warm` untuk panggung cokelat hangat atau `cool` untuk panggung biru abu.

- Pilih `theme.cardLook` `original` untuk kartu tipis klasik atau pilih `theme.look` `glass`, `graphite`, `midnight`, atau `copper` untuk material lain.

- Pilih `cards[].backStyle` dari `titanium`, `dusk`, `sand`, `amber`, atau `berry` bila satu kartu butuh kartu belakang berbeda.

- Pastikan `theme.cardLook` atau `theme.look` bukan `original` agar gaya kartu belakang itu tampil.

- Hindari visual utama berwarna hijau untuk konfigurasi baru dan pertahankan warna gambar asli bila mereproduksi karya lama.

Contoh rangka konfigurasi minimal:

```json
{
  "brand": { "wordmark": "Nama Proyek", "tagline": "Satu kalimat pengenal" },
  "theme": { "stage": "warm", "cardLook": "original" },
  "featured": ["item-1", "item-2", "item-3", "item-4", "item-5", "item-6"],
  "hero": "item-7",
  "cards": [
    { "id": "item-1", "title": "Judul kartu", "sub": "Satu kalimat pelengkap" }
  ],
  "end": { "title": "Nama Proyek", "url": "example.com/proyek" }
}
```

## Render dan periksa hasil

- Jalankan `npm run update -- <nama-proyek>` untuk membangun proyek dan melihat keyframe cepat.

- Periksa keyframe di `renders/<nama-proyek>.proof-checks/` dan perbaiki konfigurasi bila ada teks terpotong atau nama kartu tidak cocok dengan gambar.

- Jalankan `npm run update -- <nama-proyek> --draft` untuk menonton video 15 detik penuh pada 960x540 dan 30fps.

- Jalankan `npm run update -- <nama-proyek> --final` hanya setelah draft terlihat benar dan simpan hasilnya di `renders/<nama-proyek>.mp4`.

- Tambahkan `--edit-pack` pada perintah final bila pengguna meminta paket edit dan ambil enam segmen gambar tanpa suara beserta stem audio dari direktori edit.

- Periksa `report.json` dan `ffprobe.json` lalu pastikan video berdurasi 15 detik, berukuran 1920x1080, berjalan 60fps dengan 900 frame, dan memakai trek audio AAC.

- Ingat ritme tetap template ini saat memeriksa hasil. Pembukaan 0 sampai 2 detik, rotasi kartu 2 sampai 5 detik, terbang ke kartu utama 5 sampai 6 detik, kartu utama terbuka 6 sampai 10,2 detik, kartu terkumpul 10,2 sampai 13,5 detik, dan penutup 13,5 sampai 15 detik dengan cap di detik 14.

- Ketahui bahwa hanya 6 kartu yang berhenti menghadap kamera dan kartu lain hanya lewat di sisi dan kejauhan.

- Ketahui bahwa 7 kartu bisa terasa kosong saat pembukaan dan 25 kartu atau lebih bisa terasa penuh sehingga kamu harus menilai dari frame nyata.

## Atur musik dan efek suara

- Letakkan musik sendiri di `assets` proyek dan rujuk lewat `audio.music.path` dengan volume awal 0,9.

- Biarkan `audio.music.path` kosong bila ingin memakai lagu bawaan dari `.local/card-carousel/default-music.wav` atau lagu synth 120 BPM bawaan paket bila file itu tidak ada.

- Jalankan `npm run sfx -- --out examples/<nama-proyek>/assets/sfx.wav` untuk membuat trek efek suara dari titik waktu lensa lalu rujuk lewat `audio.sfx.path` dengan volume awal 1.

- Cocokkan bunyi dengan gerakan nyata di draft seperti kartu jatuh, kartu terbuka, kartu terkumpul, dan cap penutup.

- Set `audio.sfx.enabled` ke `false` bila tidak ada bunyi yang bisa disejajarkan dengan gerakan dan pertahankan musiknya.

- Set `audio.music.enabled` dan `audio.sfx.enabled` ke `false` bila pengguna meminta video tanpa suara.

- Ketahui bahwa tiap trek audio mulai dari detik 0, trek yang lebih pendek dari 15 detik diisi hening, dan trek yang lebih panjang dipotong di 15 detik.

## Review rasa

- Tonton hasil render dari awal sampai akhir tanpa jeda lalu tonton lagi frame demi frame.

- Tandai tiap frame yang terasa janggal atau plenger seperti teks yang terpotong, kartu yang tertutup, warna yang bertabrakan, atau gerakan yang patah.

- Dengarkan voice over bila proyek memakainya dan pastikan suaranya tetap jelas di atas musik pada tiap bagian.

- Nilai apakah leluconnya mendarat dengan menonton tanpa suara penjelasan tambahan dan tanpa membaca catatan pembuatnya.

- Perbaiki konfigurasi atau ganti gambar untuk tiap masalah rasa yang kamu temukan lalu render ulang draft sebelum membuat final.

- Ingat bahwa skill ini hanya alat dan selera yang bagus dilatih lewat pengulangan dan latihan terus.

## Jebakan yang perlu dihindari

- Jangan mengklaim video vertikal, durasi lain, atau gaya animasi lain bisa dibuat karena repo versi 0.1 hanya punya satu template.

- Jangan mengisi `image` tanpa `"front": "image"` bila kamu ingin gambar asli tampil karena kartu bisa tetap menampilkan kartu teks.

- Jangan menaruh file sumber sendiri di direktori hasil karena render memakai direktori sementara dan mengganti output lama hanya bila berhasil.

- Jangan memakai gambar jarak jauh langsung dari URL dan unduh dulu ke direktori proyek sebelum merujuknya.

- Jangan mengubah `timeline.json` atau `choreo.js` tanpa memahami ritme tetap karena perubahan waktu harus dijaga konsisten di kedua tempat.

- Jangan mengirim hasil lama sebagai hasil baru dan render ulang setelah tiap perubahan konfigurasi.

- Jangan melewatkan diagnosis bila render gagal dan jalankan `npm run doctor -- --render --probe` dulu sebelum menebak penyebabnya.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Guanmo Studio](https://guanmo-ai.github.io/guanmo-studio/) for mencoba template di browser sebelum memasang repo lokal.
