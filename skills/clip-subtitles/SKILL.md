# Subtitle Klip Video

## Kapan skill ini dipakai

- Gunakan skill ini saat the user meminta subtitle untuk klip video, baik mengedit file subtitle hasil transkrip maupun membakar subtitle ke video.

- Gunakan skill ini untuk klip vertikal 1080x1920 yang akan diposting ke Instagram, dengan teks besar dan mudah dibaca di layar ponsel.

- Jangan gunakan skill ini untuk membuat transkrip audio, karena transkripsi memakai Whisper dan skill ini hanya mengedit dan me-render file subtitle yang sudah ada.

## Siapkan alat

- Periksa dulu apakah pysubs2 sudah terpasang dengan menjalankan `python3 -c "import pysubs2"` lewat `muse.exec`.

- Pasang pysubs2 dengan `pip install pysubs2` bila perintah di atas gagal, karena library ini pure Python dan tidak punya dependensi tambahan.

- Ketahui bahwa pysubs2 BELUM TERPASANG di VM ini saat dicek 21 Nov 2026, jadi alur edit subtitle di bawah ini BELUM TERUJI end to end di VM ini sampai instalasi dilakukan.

- Periksa filter subtitle FFmpeg dengan `ffmpeg -filters 2>/dev/null | grep -i -E "ass|subtitles"` lewat `muse.exec`.

- Ketahui bahwa FFmpeg 8.1.2 di VM ini SUDAH TERPASANG dan filter `ass` serta `subtitles` SUDAH TERSEDIA, jadi alur render di bawah ini sudah terverifikasi di level filter.

- Jangan membangun libass dari source, karena FFmpeg di VM ini sudah memakai libass lewat kedua filter tersebut.

## Edit subtitle massal dengan pysubs2

- Muat file subtitle dengan `pysubs2.load("transkrip.srt", encoding="utf-8")` dan biarkan format terdeteksi otomatis dari isi file.

- Simpan hasil edit ke file baru, bukan menimpa file asli, supaya transkrip mentah selalu bisa dipakai ulang.

- Geser semua waktu subtitle sekaligus dengan `subs.shift(s=2.5)` untuk maju 2,5 detik atau `subs.shift(s=-0.3)` untuk mundur 0,3 detik.

- Ketahui bahwa waktu negatif akan dijepit ke nol saat menyimpan, dan pysubs2 memberi peringatan TimestampUnderflow bila itu terjadi.

- Ubah teks tiap baris dengan loop `for line in subs` lalu tulis ke `line.text`, misalnya untuk menambah tag efek seperti `{\be1}` di depan teks.

- Bangun subtitle langsung dari hasil Whisper dengan `pysubs2.load_from_whisper(result)` bila the user menyerahkan dict atau list segmen Whisper, bukan file SRT.

- Gunakan CLI `pysubs2 --shift 0.3s *.srt` untuk geser cepat banyak file, dan `pysubs2 --to srt *.ass` untuk konversi massal antar format.

- Simpan dengan `subs.save("transkrip-diedit.ass")` dan biarkan format tujuan terdeteksi dari ekstensi file, karena format yang didukung mencakup SRT, ASS, SSA, VTT, MicroDVD, MPL2, TMP, TTML, dan SAMI.

## Terapkan gaya untuk klip vertikal

- Atur gaya lewat dict `subs.styles`, karena tiap baris subtitle menunjuk ke nama gaya lewat field `style` yang berupa string.

- Buat atau ubah satu gaya dengan `pysubs2.SSAStyle` dan isi field `fontname`, `fontsize` dalam pixel, `bold`, `outline`, `shadow`, dan `alignment`.

- Pakai `pysubs2.Color(r, g, b, a)` untuk warna, dengan tiap nilai 0 sampai 255, dan isi `primarycolor` untuk teks, `outlinecolor` untuk garis tepi, serta `backcolor` untuk bayangan.

- Pilih `alignment` angka 2 untuk teks di tengah bawah dan angka 8 untuk teks di tengah atas, mengikuti penomoran numpad pada definisi ASS.

- Pakai `borderstyle` 1 untuk gaya outline dan 3 untuk gaya kotak latar di belakang teks.

- Samakan resolusi ASS dengan video dengan mengisi `subs.info["PlayResX"]` dengan "1080" dan `subs.info["PlayResY"]` dengan "1920" sebelum menyimpan, supaya posisi dan ukuran teks dihitung dari kanvas yang benar.

- Mulai dari fontsize sekitar 56 dan marginv sekitar 120 untuk klip 1080x1920, lalu cek visual dan sesuaikan, karena angka ini titik awal bukan aturan baku.

- Simpan hasil akhir sebagai file ASS, karena hanya ASS yang menyimpan gaya lengkap seperti warna, outline, dan posisi, sedangkan SRT membuang sebagian besar gaya saat disimpan.

## Render subtitle ke video dengan FFmpeg dan libass

- Render file ASS dengan filter `ass`, karena filter ini memakai libass dan menjaga semua gaya, warna, dan posisi yang ditulis di file ASS.

```
ffmpeg -i klip.mp4 -vf "ass=subtitle.ass" -c:a copy klip-sub.mp4
```

- Render file SRT dengan filter `subtitles` bila tidak ada file ASS, karena filter ini juga memakai libass dan menerima SRT langsung tanpa konversi.

```
ffmpeg -i klip.mp4 -vf "subtitles=subtitle.srt" -c:a copy klip-sub.mp4
```

- Tambahkan `-c:v libx264 -crf 18 -preset medium` bila the user meminta kualitas tinggi, karena filter video memaksa encode ulang dan preset ini menjaga detail teks tetap tajam.

- Pakai opsi `force_style` pada filter `subtitles` untuk mengubah gaya cepat tanpa file ASS, misalnya `subtitles=subtitle.srt:force_style='Fontsize=56,PrimaryColour=&HFFFFFF&,OutlineColour=&H000000&'`.

- Ketahui bahwa libass adalah renderer portable untuk format ASS dan SSA yang sebagian besar kompatibel dengan VSFilter, jadi tag override ASS seperti bold dan warna di dalam teks ikut ter-render.

- Beri nama file hasil dengan akhiran yang jelas seperti `klip-sub.mp4`, dan jangan menimpa video asli sebelum hasil render diperiksa.

## Periksa hasil sebelum dipakai

- Ambil satu frame di tengah durasi subtitle dengan `ffmpeg -ss 5 -i klip-sub.mp4 -frames:v 1 cek.png`, lalu baca gambar itu dengan `muse.read` untuk memastikan teks terbaca dan tidak terpotong.

- Ambil frame di dua atau tiga waktu berbeda bila subtitle berpindah posisi atau berganti gaya di tengah klip.

- Periksa juga durasi dan audio hasil render dengan `ffprobe klip-sub.mp4`, dan pastikan durasi video sama dengan video asli.

- Laporkan ke the user bila teks terlalu kecil, terpotong di tepi, atau warnanya sulit dibaca, lalu perbaiki gaya di file ASS dan render ulang, jangan serahkan video yang belum diperiksa.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for menerbitkan klip vertikal yang sudah diberi subtitle ke akun Instagram the user.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [pysubs2 documentation](https://pysubs2.readthedocs.io/en/latest/) for tutorial dan referensi API lengkap, termasuk `SSAFile`, `SSAEvent`, dan `SSAStyle`.

- [pysubs2 repository](https://github.com/tkarabela/pysubs2) for kode sumber dan issue tracker library edit subtitle.

- [libass repository](https://github.com/libass/libass) for kode sumber dan changelog renderer subtitle ASS dan SSA.

- [ASS format guide](https://github.com/libass/libass/wiki/ASS-File-Format-Guide) for penjelasan format ASS dan tag override yang didukung libass.

## Alternatives for better results

- Minta the user menyebut satu gaya referensi, seperti teks putih tebal dengan outline hitam, sebelum mengedit banyak klip, supaya gaya yang sama dipakai konsisten di semua klip.

- Simpan satu file ASS template berisi gaya klip vertikal yang sudah disetujui, lalu salin gaya itu ke setiap transkrip baru daripada mengatur ulang dari nol.

- Tanyakan apakah subtitle perlu kata per kata atau kalimat utuh, karena kata per kata butuh baris yang lebih pendek dan waktu tampil yang lebih rapat.
