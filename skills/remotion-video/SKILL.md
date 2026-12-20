# Remotion Video

## Kapan skill ini dipakai

- Gunakan skill ini saat user meminta video dasar yang dibuat dengan Remotion dan React.

- Gunakan skill ini untuk project video baru, satu komposisi sederhana, atau render pertama dari project Remotion yang sudah ada.

- Jangan gunakan skill ini untuk mengedit video di editor timeline tradisional atau untuk menghasilkan video dengan model AI generatif.

## Siapkan project baru

- Periksa Node.js sudah terpasang sebelum membuat project karena Remotion membutuhkannya.

- Jalankan `npx create-video@latest --yes --blank my-video` untuk membuat project kosong bernama my-video.

- Masuk ke folder project dengan `cd my-video` lalu jalankan `npx remotion skills add` bila kamu memakai coding agent.

- Jalankan `npm run dev` untuk membuka Remotion Studio dan melihat preview interaktif video kamu.

- Pilih template Hello World dengan `npx create-video@latest --hello-world` bila kamu mau contoh isi yang langsung bisa diputar, karena template blank merender video kosong sampai kamu menambah konten.

- Lewati Alpine Linux dan nixOS karena keduanya tidak didukung, dan periksa persyaratan sistem di halaman getting started bila kamu memakai macOS lama atau distro Linux.

## Daftarkan komposisi

- Daftarkan setiap video sebagai satu `Composition` di komponen root project, di dalam fragment yang didaftarkan dengan `registerRoot`.

- Beri setiap komposisi `id` yang unik dan hanya berisi huruf, angka, dan tanda hubung.

- Tentukan `width`, `height`, `fps`, dan `durationInFrames` di setiap komposisi, dan hitung durasi dari frame, contohnya 300 frame pada 30 fps berarti 10 detik.

- Teruskan komponen video lewat prop `component` atau muat malas lewat `lazyComponent` dengan dynamic import, dan jangan isi keduanya sekaligus.

- Isi `defaultProps` hanya dengan nilai yang bisa diserialisasi ke JSON karena fungsi dan class akan hilang saat render.

## Susun timeline dan animasi

- Bagi video menjadi klip dengan `Sequence` dan atur tiap klip lewat `from` dan `durationInFrames` supaya klip berjalan berurutan.

- Baca frame saat ini di dalam komponen dengan `useCurrentFrame`, dan ingat frame pertama bernomor 0 serta frame di dalam `Sequence` dihitung relatif terhadap awal klip itu.

- Petakan rentang frame ke rentang nilai lain dengan `interpolate` untuk menganimasikan properti seperti opacity atau posisi.

- Simpan aset seperti gambar, video, dan audio di folder `public` project lalu rujuk aset itu dengan `staticFile`, dan tampilkan gambar dengan komponen `Img` dari Remotion.

## Render video

- Pratinjau dulu di Remotion Studio dan perbaiki tampilan sebelum render akhir.

- Klik tombol Render di Remotion Studio, pilih pengaturan, lalu konfirmasi dengan tombol Render video.

- Render dari terminal dengan `npx remotion render HelloWorld`, dan ganti HelloWorld dengan `id` komposisi kamu.

- Jalankan `npx remotion render` tanpa `id` untuk memunculkan pemilih komposisi di terminal interaktif, dan ingat perintah ini gagal di CI sambil menampilkan daftar `id` yang tersedia.

- Tambahkan path output di akhir perintah bila kamu mau menimpa lokasi file hasil render.

- Baca halaman LICENSE di repo sebelum memakai video untuk keperluan komersial karena Remotion memakai lisensi khusus dan beberapa kasus butuh lisensi perusahaan.

## Review rasa

- Tonton hasil render frame demi frame setelah render selesai dan tandai setiap frame yang terasa janggal atau plenger.

- Periksa apakah voice over masih jelas di atas musik, dan turunkan volume musik atau rapikan jeda bila suara tenggelam.

- Uji apakah setiap lelucon mendarat dengan menonton tanpa ekspektasi, dan potong atau ganti lelucon yang tidak memancing reaksi.

- Ingat skill ini hanya alat, dan selera yang bagus dilatih lewat pengulangan dan latihan terus.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Remotion Docs](https://www.remotion.dev/docs) untuk panduan instalasi, video pertama, dan referensi API resmi.

## Alternatives for better results

- Minta coding agent memakai Remotion Skills dengan perintah `/remotion-create` untuk membuat draf video pertama dari prompt, lalu perbaiki hasilnya di Studio atau di kode.
