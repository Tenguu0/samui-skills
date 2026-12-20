# Stickman Story

## Kapan memakai skill ini

- Gunakan skill ini saat pengguna ingin membuat video dokumenter edukasi bergaya stickman dengan Remotion dan React, berdasarkan starter kit stickman-story.

- Gunakan skill ini saat pengguna meminta adegan stickman baru, perubahan karakter, ruangan, kamera, caption, narasi, atau render MP4 vertikal dari proyek tersebut.

- Gunakan skill ini untuk video pendek vertikal 1080 kali 1920 pada 30 fps yang memakai komponen kit ini.

- Jangan gunakan skill ini untuk video live action, animasi 3D, atau proyek Remotion lain yang tidak memakai kit ini.

## Siapkan proyek

- Ambil salinan repo publik ahmadaryanto/stickman-story dari GitHub pada branch main.

- Pasang dependensi dengan `npm ci` karena perintah itu memakai versi persis dari `package-lock.json`.

- Periksa versi Node dengan `node -v` dan `npm -v` bila instalasi gagal, karena kit ini diuji dengan Node.js 24.18.0 dan npm 11.16.0.

- Jalankan `npm run typecheck` dan lanjutkan hanya bila perintah itu selesai tanpa error.

- Daftar komposisi dengan `npx remotion compositions src/index.ts` dan catat tiga ID yang tersedia.

- Buka `CLAUDE.md` di root proyek sebelum mengubah apa pun, karena file itu memetakan setiap komponen ke lokasinya.

- Baca hanya dokumen yang relevan dengan tugasmu dari folder `docs`, dan jangan membaca seluruh proyek untuk perubahan kecil.

## Pahami isi kit

- Kit ini berisi tiga komposisi contoh dan komponen yang bisa dipakai ulang, bukan mesin produksi lengkap.

- Komposisi pertama bernama `Example01-WalkingStickman` dengan durasi 150 frame atau 5 detik dan berisi karakter yang berjalan.

- Komposisi kedua bernama `Example02-OfficeScene` dengan durasi 360 frame atau 12 detik dan berisi karakter yang duduk dan mengetik di kantor.

- Komposisi ketiga bernama `Example03-MiniDocumentary` dengan durasi 330 frame atau 11 detik dan berisi tiga adegan dengan papan dan narasi opsional.

- Rig karakter tinggal di `src/rig/Stickman.tsx` dan pose tersedia di `src/rig/poses.ts` dengan nama `idle`, `walk`, `sit`, `typing`, `point`, `cheer`, dan `mix`.

- Preset pakaian tinggal di `src/rig/looks.tsx` dengan nama `CASUAL`, `SHIRT_ORANGE`, dan `JACKET_BLUE`.

- Perabot ruangan tinggal di `src/environment/Furniture.tsx` dengan nama `Wall`, `Floor`, `Desk`, `Monitor`, `OfficeChair`, `Board`, `Label`, `Glow`, dan `Cone`.

- Kamera dan lapisan parallax tinggal di `src/camera/Camera2D.tsx` dengan nama `Camera2D` dan `Layer`.

- Fungsi easing dan keyframe tinggal di `src/motion/ease.ts` dengan nama `prog`, `keys`, `keysObj`, dan `spline`.

- Caption tinggal di `src/captions/CaptionTrack.tsx` dan narasi opsional tinggal di `src/audio/Narration.tsx`.

- Warna, font, dan ukuran frame tinggal di `src/styles/palette.ts` dengan lebar 1080, tinggi 1920, dan 30 fps.

- Kit ini tidak menyertakan file audio, gambar, atau logo apa pun, jadi pengguna harus menyediakan narasinya sendiri.

## Bangun adegan baru

- Ikuti urutan REUSE lalu RESKIN lalu NEW pada setiap adegan baru.

- Salin contoh terdekat dari folder `src/scenes` dan ubah salinannya, dan jangan menulis adegan dari nol bila contoh sudah mencakup kebutuhanmu.

- Ubah warna, teks, posisi, preset pakaian, nomor frame, atau caption terlebih dahulu, karena sebagian besar adegan baru hanya butuh perubahan itu.

- Tulis kode baru hanya bila REUSE dan RESKIN tidak bisa memenuhi kebutuhan, dan simpan bagian baru itu di folder yang sesuai di bawah `src`.

- Bangun satu adegan dalam satu waktu dan pratinjau adegan itu sebelum pindah ke adegan berikutnya.

- Daftarkan setiap adegan baru di `src/Root.tsx` sebagai `Composition` dengan `durationInFrames`, `fps={FPS}`, `width={W}`, dan `height={H}`.

- Gabung beberapa adegan dalam satu komposisi dengan `Sequence` dan atur `from` serta `durationInFrames` untuk tiap adegan.

- Ambil frame dengan `useCurrentFrame()` dan pastikan frame yang sama selalu menggambar gambar yang sama, tanpa timer dan tanpa angka acak tanpa seed.

## Atur karakter dan ruangan

- Buat karakter baru dengan menyalin preset pakaian lalu ubah warnanya, contohnya `{...CASUAL, top: "#6B3E2E", coat: "#2A2D33"}`.

- Letakkan karakter berdiri pada `y={FLOOR}` agar kakinya menempel di lantai dan tidak melayang.

- Dudukkan karakter dengan `anchor="hip"` dan posisi kaki dari `seatedAnchor`, lalu pakai pose `sit` atau `typing`.

- Hitung fase jalan dengan rumus `phase = distance / (STRIDE * scale)` agar kaki tetap menempel di lantai saat karakter berjalan.

- Jaga tangan yang dijangkau dengan `reachL` dan `reachR` dalam jarak sekitar 140 unit dari bahu.

- Gambar ruangan dari belakang ke depan pada lapisan, dengan dinding pada `Layer depth={0.5}` dan karakter serta lantai pada `Layer depth={1}`.

- Padukan dua pose dengan `mix(poseA, poseB, k)` dan naikkan `k` dari 0 ke 1 untuk transisi yang halus.

- Arahkan karakter menunjuk dengan `point(base, k)` dan naikkan `k` dari 0 ke 1.

## Atur kamera

- Beri setiap objek kamera empat nilai yaitu `x`, `y`, `zoom`, dan `rot`, dan isi `rot` dengan 0 bila tidak ada rotasi.

- Buat keyframe kamera dengan `keysObj` dan teruskan hasilnya ke `Camera2D`.

- Letakkan dinding pada lapisan jauh dan karakter pada lapisan dekat agar gerakan parallax terasa saat kamera bergerak.

- Periksa setiap gerakan kamera pada still sebelum render penuh, karena lompatan atau berhenti mendadak hanya terlihat saat gambar diperiksa.

## Sinkronkan narasi dan caption

- Salin file MP3 narasi ke `public/audio`, contohnya `public/audio/my-narration.mp3`.

- Ukur durasi narasi dalam detik lalu kalikan dengan 30 untuk mendapat durasi dalam frame.

- Sesuaikan konstanta `SCENE1`, `SCENE2`, dan `SCENE3` di `Example03MiniDocumentary.tsx` agar total durasi adegan minimal sama dengan durasi narasi.

- Panjangkan adegan bila narasi terpotong dan jangan pernah mempercepat atau memperlambat suara untuk mengejar durasi adegan.

- Teruskan file narasi ke komposisi dengan `--props='{"narration":"audio/my-narration.mp3"}'` saat render.

- Jaga volume narasi pada nilai bawaan 0.9 di komponen `Narration` kecuali pengguna meminta nilai lain.

- Tulis setiap caption sebagai `{from, to, text, pos, y}` dan teruskan daftarnya ke `CaptionTrack`.

- Pilih posisi caption dari nama `top`, `upper`, `mid`, atau `lower`, dengan `lower` sebagai bawaan pada tinggi 1380 piksel.

- Batasi caption sampai dua baris dengan memakai `\n` untuk baris kedua dan jaga teks di dalam margin 90 piksel di kiri dan kanan.

- Cocokkan waktu mulai dan selesai caption dengan kata yang terdengar di Remotion Studio.

- Pindahkan caption dengan `pos` atau `y` bila caption menutupi wajah karakter atau diagram penting.

- Ingat bahwa kit ini tidak punya sistem subtitle otomatis dan tidak punya penghindar tabrakan otomatis, jadi periksa penempatan caption sendiri.

## Pratinjau dan render

- Jalankan `npm run typecheck` dan perbaiki error sebelum render, karena baris pertama error biasanya menyebut nama file dan nomor baris.

- Jalankan `npm run studio` lalu buka `http://localhost:3000` dan pilih komposisi untuk pratinjau interaktif.

- Simpan satu still dengan `npm run still -- <Id> out/check.png --frame=<n>` untuk memeriksa momen yang meragukan sebelum render penuh.

- Simpan still pada awal setiap caption, pada tengah caption, dan pada setiap gerakan kamera.

- Render video penuh dengan `npm run render -- <Id> out/<name>.mp4` dan folder `out` akan dibuat otomatis.

- Tonton file MP4 hasil render dari awal sampai akhir, karena render yang selesai tanpa error masih bisa berisi caption yang salah atau kata yang terpotong.

## Review rasa

- Tonton hasil render dari awal sampai akhir tanpa jeda dan catat setiap momen yang terasa janggal.

- Periksa frame satu per satu pada momen yang meragukan dengan perintah still, lalu perbaiki posisi, timing, atau teks pada frame itu.

- Dengarkan voice over di atas musik dan turunkan volume musik atau naikkan volume narasi bila ada kata yang tertutup musik.

- Uji setiap lelucon pada penonton baru bila memungkinkan dan potong atau ganti lelucon yang tidak membuat orang tersenyum.

- Periksa kaki karakter pada setiap langkah jalan dan perbaiki fase jalan bila kaki melayang atau menembus lantai.

- Periksa setiap caption dan pastikan caption muncul tepat saat kata diucapkan dan hilang sebelum kalimat berikutnya dimulai.

- Ingat bahwa skill ini hanya alat dan selera yang bagus dilatih lewat pengulangan dan latihan terus, jadi simpan adegan yang berhasil sebagai komponen yang bisa dipakai ulang.

## Perangkap yang perlu dihindari

- Jangan mempercepat narasi untuk mengejar durasi adegan, karena suara yang dipercepat terdengar robotik.

- Jangan lupa mengisi `rot` pada objek kamera, karena objek kamera tanpa `rot` adalah penyebab umum error typecheck.

- Jangan menaruh karakter berdiri tanpa `y={FLOOR}`, karena karakter akan melayang di atas lantai atau tenggelam ke dalamnya.

- Jangan membuat ulang komponen yang sudah berfungsi, karena strategi kit ini adalah memakai ulang lalu mengubah tampilan.

- Jangan menambahkan watermark, handle, atau logo kecuali pengguna memintanya secara eksplisit.

- Jangan menambahkan file audio atau suara, karena pengguna menyediakan narasi di `public/audio`.

- Jangan melakukan commit atau publish apa pun tanpa persetujuan pengguna.

- Jangan mengkloning suara orang lain tanpa izin, dan kloning hanya suara yang kamu miliki atau berhak kamu pakai.

- Jangan memakai angka, tanggal, atau klaim dari naskah AI tanpa memeriksa sumber yang bisa dipercaya sebelum video dipublikasikan.

- Jangan mengharapkan render bekerja tanpa internet pada percobaan pertama, karena Remotion mengunduh headless browser dan font Inter dari Google Fonts membutuhkan koneksi.

- Tutup program yang memakai port 3000 bila Remotion Studio tidak bisa dibuka, lalu jalankan studio lagi.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Remotion](https://www.remotion.dev/) for dokumentasi framework video dari kode dan panduan resmi.

- [Remotion Docs](https://www.remotion.dev/docs/the-fundamentals) for dasar-dasar Remotion sebelum membangun adegan.

- [Remotion AI Skills](https://www.remotion.dev/docs/ai/skills) for panduan resmi Remotion bagi coding agent, termasuk perintah instalasi opsional `npx skills add remotion-dev/skills`.

- [Node.js](https://nodejs.org/) for mengunduh Node.js bila versi yang terpasang terlalu lama.

- [stickman-story](https://github.com/ahmadaryanto/stickman-story) for repo starter kit, README, dan panduan komponen.

## Alternatives for better results

- Rekam narasi dengan suaramu sendiri bila tidak ingin memakai layanan text to speech, karena kit ini menerima MP3 apa pun dari folder `public/audio`.

- Simpan karakter, properti, latar, dan adegan yang sudah berhasil sebagai komponen bernama jelas dan pakai ulang komponen itu di video berikutnya, karena membangun ulang hal yang sama dari nol menghabiskan banyak token.

- Minta model yang lebih ringan untuk edit rutin seperti mengubah angka dan teks, dan simpan model yang lebih kuat untuk desain adegan yang kompleks.

- Bagi naskah panjang menjadi lima adegan dengan satu ide per adegan, agar penonton mudah mengikuti cerita.
