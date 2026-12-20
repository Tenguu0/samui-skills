# Clip Edit Export

## Kapan skill ini dipakai

- Gunakan skill ini saat the user meminta klip vertikal disusun dengan kode lalu diperhalus dan diekspor untuk Instagram.

- Gunakan skill ini untuk menyusun klip dengan Editly, memperbesar frame dengan Real-ESRGAN, menambah frame perantara dengan RIFE, memproses video lewat Python dengan PyAV, dan mengekspor di browser dengan Mediabunny.

- Jangan gunakan skill ini untuk export atau konversi biasa dengan FFmpeg karena tugas itu milik skill ffmpeg-export di `~/workspace/custom-skills/ffmpeg-export/SKILL.md`.

- Tanyakan durasi target, urutan klip, dan teks yang tampil sebelum mulai bila the user belum menyebutkannya.

## Status di VM ini

- Kelima alat di skill ini belum terinstal di VM ini dan belum pernah dijalankan di sini.

- Tandai setiap langkah instalasi dan pemakaian di bawah ini sebagai belum teruji sampai ada satu run nyata yang berhasil di VM ini.

- Jangan klaim satu pun perintah di bawah ini sudah terbukti jalan sebelum run itu ada.

## Siapkan alat

- Pasang Node.js versi LTS terbaru sebelum memakai Editly atau Mediabunny karena keduanya berjalan di atas Node dan npm.

- Pasang Python 3.12 atau lebih baru sebelum memakai PyAV karena wheel PyAV di PyPI mensyaratkan Python 3.12 atau lebih baru.

- Pasang PyTorch 1.7 atau lebih baru sebelum memakai Real-ESRGAN atau RIFE karena keduanya berjalan di atas PyTorch.

- Siapkan GPU bila tersedia karena Real-ESRGAN dan RIFE jauh lebih cepat di GPU daripada di CPU.

- Simpan salinan klip asli sebelum memproses apa pun bila klip asli tidak bisa dibuat ulang.

## Susun klip dengan Editly

- Pasang Editly secara global dengan `npm i -g editly` lalu jalankan `editly --help` untuk melihat opsi CLI yang tersedia.

- Pastikan `ffmpeg` dan `ffprobe` tersedia di `PATH` sebelum menjalankan Editly karena Editly memanggil keduanya di balik layar.

- Tulis edit spec sebagai file JSON5 dengan field `outPath`, `width`, `height`, `fps`, dan `clips` sebagai tulang punggung susunan klip.

- Set `width` ke 1080 dan `height` ke 1920 dengan `fps` 30 untuk klip vertikal Instagram 9 banding 16.

- Isi tiap entri `clips` dengan satu atau beberapa `layers` dan atur `duration` per klip agar total durasi sesuai target.

- Pakai layer `video` dengan `path`, `cutFrom`, dan `cutTo` untuk memotong segmen dari klip sumber.

- Pakai `resizeMode` bernilai `cover` agar video mengisi penuh layar vertikal tanpa bar hitam.

- Pakai layer `title` atau `subtitle` dengan `text` dan `textColor` untuk teks di atas video.

- Pakai layer `image-overlay` dengan `position`, `width`, dan `height` untuk menempel logo atau gambar di atas video.

- Atur `transition` per klip dengan `name` dan `duration` untuk pergantian antar klip.

- Pilih nama transisi dari galeri gl-transitions atau pakai `directional-left`, `directional-right`, `directional-up`, `directional-down`, `random`, atau `dummy`.

- Tambahkan `audioFilePath` untuk musik latar dan set `keepSourceAudio` ke true bila audio asli klip harus tetap terdengar.

- Jalankan `editly my-spec.json5 --out output.mp4` untuk render hasil akhir dari edit spec.

- Tambahkan flag `--fast` untuk render preview cepat beresolusi rendah sebelum render final.

- Pakai API JavaScript dengan `import editly from "editly"` lalu panggil `editly(editSpec)` bila susunan klip dibuat dinamis dari kode.

## Perbesar frame dengan Real-ESRGAN

- Unduh repo Real-ESRGAN lalu pasang dependensinya dengan `pip install basicsr`, `pip install facexlib`, `pip install gfpgan`, dan `pip install -r requirements.txt`.

- Jalankan `python setup.py develop` di dalam folder repo untuk mengaktifkan paket Real-ESRGAN.

- Unduh bobot model yang dibutuhkan ke folder `weights` sebelum inferensi karena repo tidak menyertakan bobot model.

- Unduh `RealESRGAN_x4plus.pth` untuk gambar dan video umum dari halaman release proyek.

- Unduh `RealESRGAN_x4plus_anime_6B.pth` untuk gambar bergaya anime karena model ini lebih kecil dan dioptimalkan untuk anime.

- Pilih model AnimeVideo-v3 untuk video animasi karena model ini dibuat khusus untuk video anime.

- Jalankan `python inference_realesrgan.py -n RealESRGAN_x4plus -i inputs` untuk memperbesar semua gambar di folder `inputs` dengan skala 4 kali.

- Tambahkan `--outscale 3.5` bila skala akhir yang diinginkan bukan 4 kali karena program akan resize hasil dengan LANCZOS4.

- Tambahkan `--face_enhance` bila ada wajah yang perlu diperbaiki dengan GFPGAN.

- Tambahkan `--tile 400` bila memori GPU tidak cukup untuk memproses gambar besar sekaligus.

- Proses video dengan cara mengekstrak frame menjadi gambar lalu jalankan Real-ESRGAN per frame dan rangkai kembali menjadi video.

- Rujuk skill ffmpeg-export untuk langkah ekstrak frame dan rangkai ulang karena skill ini tidak menduplikasi perintah FFmpeg.

- Pakai executable portabel realesrgan-ncnn-vulkan sebagai alternatif bila lingkungan Python dan PyTorch tidak tersedia.

## Interpolasi frame dengan RIFE

- Pasang dependensi RIFE dengan `pip3 install -r requirements.txt` di dalam folder repo.

- Unduh bobot model HD dari tautan Google Drive di README proyek lalu letakkan di folder `train_log` sebelum menjalankan inferensi.

- Jalankan `python3 inference_video.py --exp=1 --video=video.mp4` untuk interpolasi 2 kali lipat dari frame rate asal.

- Jalankan `python3 inference_video.py --exp=2 --video=video.mp4` untuk interpolasi 4 kali lipat dari frame rate asal.

- Tambahkan `--scale=0.5` untuk video 4K karena resolusi proses yang lebih kecil menjaga hasil tetap stabil dan hemat memori.

- Tambahkan `--scale=2.0` bila hasil interpolasi menampilkan pola acak yang tidak wajar.

- Tambahkan `--fps=60` untuk efek slow motion dan ingat bahwa audio akan dihapus dari hasil slow motion.

- Jalankan `python3 inference_video.py --exp=2 --img=input/` untuk membaca video dari urutan file PNG bernama angka seperti `0.png` sampai `612.png`.

- Jalankan `python3 inference_img.py --img img0.png img1.png --exp=4` untuk interpolasi 16 kali lipat di antara dua gambar.

- Rujuk skill ffmpeg-export untuk merangkai PNG hasil interpolasi menjadi MP4 karena skill ini tidak menduplikasi perintah FFmpeg.

## Proses video dengan PyAV

- Pasang PyAV dengan `pip install av` dan pastikan Python 3.12 atau lebih baru sudah dipakai.

- Pakai `conda install av -c conda-forge` sebagai alternatif bila lingkungan conda lebih cocok untuk the user.

- Buka video dengan `av.open` lalu iterasi paket dan frame dari stream video untuk membaca tiap frame secara berurutan.

- Ubah tiap frame menjadi array NumPy dengan `to_ndarray` agar frame bisa diolah dengan pustaka Python lain.

- Tulis frame hasil olahan kembali ke container output dengan encoder PyAV bila pipeline membutuhkan encode dari Python.

- Pilih PyAV hanya bila pekerjaan butuh akses presisi ke container, stream, paket, codec, dan frame karena PyAV memberi kontrol langsung ke pustaka FFmpeg.

- Pakai perintah `ffmpeg` biasa lewat skill ffmpeg-export bila pekerjaan hanya transcode, potong, atau resize sederhana karena PyAV akan lebih merepotkan untuk tugas itu.

## Ekspor di browser dengan Mediabunny

- Pasang Mediabunny dengan `npm install mediabunny` di proyek JavaScript atau TypeScript.

- Pakai tag script dari build release proyek sebagai alternatif bila proyek tidak memakai npm dan butuh objek global `Mediabunny`.

- Baca metadata file dengan `Input` dan `BlobSource` lalu panggil `computeDuration` untuk durasi dan `getPrimaryVideoTrack` untuk track video utama.

- Ambil lebar dan tinggi tampilan dengan `getDisplayWidth` dan `getDisplayHeight` dari track video sebelum memutuskan ukuran output.

- Buat file baru dengan `Output`, format `Mp4OutputFormat`, dan target `BufferTarget` untuk menulis MP4 ke memori.

- Tambahkan track video dari elemen canvas dengan `CanvasSource` dan codec `avc` lalu panggil `start`, tambah frame, dan `finalize`.

- Konversi file dengan `Conversion` yang diinisialisasi dari `Input` dan `Output` lalu jalankan `execute` untuk mengubah MP4 menjadi WebM atau format lain.

- Pilih format output `WebMOutputFormat` untuk WebM dan `Mp4OutputFormat` untuk MP4 sesuai kebutuhan platform tujuan.

- Andalkan WebCodecs di browser modern untuk encode dan decode yang dipercepat hardware karena Mediabunny dibangun di atas WebCodecs.

- Ingat bahwa Mediabunny berjalan di browser dan di Node lewat paket server karena pustaka ini murni TypeScript tanpa dependensi.

## Periksa hasil

- Putar beberapa detik awal, tengah, dan akhir file hasil untuk memastikan gambar tidak rusak dan audio tetap sinkron dengan video.

- Periksa resolusi akhir 1080x1920 dan frame rate 30 fps sebelum file diserahkan ke the user.

- Bandingkan durasi akhir dengan durasi target dan perbaiki edit spec bila selisihnya melebihi toleransi the user.

- Simpan edit spec dan perintah yang berhasil bersama nama file output agar klip yang sama bisa dibuat ulang tanpa menebak ulang parameter.

## Websites

- [Editly](https://github.com/mifi/editly) for susun klip dengan kode lewat CLI atau API JavaScript.

- [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) for pulihkan dan perbesar resolusi frame video dan gambar.

- [RIFE](https://github.com/hzwer/ECCV2022-RIFE) for interpolasi frame perantara dan slow motion.

- [PyAV](https://github.com/PyAV-Org/PyAV) for dekode dan proses video di Python dengan binding FFmpeg.

- [Mediabunny](https://github.com/Vanilagy/mediabunny) for konversi dan ekspor media langsung di browser.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
