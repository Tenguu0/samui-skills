# FFmpeg Export

## Kapan skill ini dipakai

- Gunakan skill ini saat the user meminta export atau konversi video dan audio dengan FFmpeg.

- Gunakan skill ini untuk transcode antar format, ubah container tanpa re-encode, resize, potong durasi, ekstrak audio, dan ubah frame rate.

- Jangan gunakan skill ini untuk merekam layar, mengedit timeline, atau membuat animasi dari nol karena itu di luar cakupan export dan konversi.

## Periksa input sebelum export

- Jalankan `ffprobe -hide_banner masukan.mp4` untuk melihat codec, resolusi, durasi, dan jumlah stream sebelum memilih perintah export.

- Jalankan `ffmpeg -version` bila perintah gagal karena perilaku bisa berbeda antar versi FFmpeg.

- Simpan salinan file asli sebelum export bila file asli tidak bisa dibuat ulang.

## Transcode dan ubah format

- Jalankan `ffmpeg -i masukan.mp4 keluaran.webm` untuk transcode sederhana dan biarkan FFmpeg memilih codec bawaan dari ekstensi file output.

- Jalankan `ffmpeg -i masukan.mp4 -c:v libx264 -preset medium -crf 23 -c:a aac -b:a 128k keluaran.mp4` untuk hasil MP4 H.264 yang kompatibel luas dengan kualitas terkendali.

- Jalankan `ffmpeg -i masukan.mp4 -c copy keluaran.mkv` untuk pindah container tanpa re-encode saat codec asal sudah didukung container tujuan.

- Tambahkan `-movflags +faststart` pada output MP4 untuk web agar pemutaran bisa mulai sebelum file selesai diunduh.

- Tambahkan `-y` untuk menimpa file output tanpa konfirmasi atau `-n` untuk membatalkan bila file output sudah ada.

## Ubah ukuran dan potong

- Jalankan `ffmpeg -i masukan.mp4 -vf scale=1280:-2 keluaran.mp4` untuk resize ke lebar 1280 piksel sambil menjaga rasio aspek.

- Jalankan `ffmpeg -ss 00:01:30 -i masukan.mp4 -t 00:00:30 keluaran.mp4` untuk memotong 30 detik mulai dari 1 menit 30 detik.

- Letakkan `-ss` sebelum `-i` untuk pencarian cepat dan sesudah `-i` untuk potongan yang akurat pada frame.

- Jalankan `ffmpeg -i masukan.mp4 -r 30 keluaran.mp4` untuk mengubah frame rate output menjadi 30 fps.

## Atur audio

- Jalankan `ffmpeg -i masukan.mp4 -vn -c:a libmp3lame -b:a 192k keluaran.mp3` untuk mengekstrak audio menjadi MP3.

- Jalankan `ffmpeg -i masukan.mp4 -c:a aac -b:a 128k keluaran.mp4` untuk mengganti audio menjadi AAC 128 kbps.

- Jalankan `ffmpeg -i masukan.mp4 -an keluaran.mp4` untuk membuang semua stream audio dari output.

- Jalankan `ffmpeg -i masukan.mp4 -ar 48000 -ac 2 keluaran.mp4` untuk menyeragamkan audio ke sample rate 48 kHz dan stereo.

## Atur kualitas dan kecepatan

- Turunkan nilai `-crf` untuk kualitas lebih tinggi dan naikkan untuk file lebih kecil pada encoder libx264 dan libx265.

- Pilih `-preset` lebih lambat seperti `slow` untuk kompresi lebih efisien dan lebih cepat seperti `veryfast` bila waktu encode lebih penting daripada ukuran file.

- Gunakan `-c:v libx265` untuk file lebih kecil daripada H.264 pada kualitas yang sama bila perangkat tujuan mendukung HEVC.

- Gunakan `-c:v libvpx-vp9 -c:a libopus keluaran.webm` untuk output WebM VP9 dan Opus yang terbuka di browser modern.

## Periksa hasil export

- Jalankan `ffprobe -v error -show_format -show_streams keluaran.mp4` untuk memastikan durasi, resolusi, codec, dan stream audio sesuai rencana.

- Putar beberapa detik awal, tengah, dan akhir file hasil export untuk memastikan gambar tidak rusak dan audio tetap sinkron dengan video.

- Bandingkan ukuran file hasil export dengan target dan ulangi export dengan `-crf` lebih tinggi bila file jauh lebih besar dari target.

- Simpan perintah export yang berhasil bersama nama file output agar export yang sama bisa diulang tanpa menebak ulang flag.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [FFmpeg](https://ffmpeg.org/) for situs resmi proyek dan tautan ke semua dokumentasi.

- [ffmpeg Documentation](https://ffmpeg.org/ffmpeg.html) for daftar lengkap opsi, filter, dan contoh perintah ffmpeg.

## Alternatives for better results

- Gunakan `-c copy` daripada re-encode bila hanya butuh pindah container karena hasilnya lebih cepat dan tanpa penurunan kualitas.

- Ekstrak audio dulu dengan `-vn` bila hanya audio yang dibutuhkan daripada mengekspor video lengkap lalu membuang gambarnya.

- Minta the user memilih antara ukuran file kecil dan kualitas tertinggi bila keduanya bertabrakan karena tidak ada preset yang memaksimalkan keduanya sekaligus.
