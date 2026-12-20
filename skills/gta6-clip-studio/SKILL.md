# GTA VI Clip Studio

## Gambaran alur

- Buat klip vertikal 1080x1920 untuk Instagram @tenguu_0 dengan caption Bahasa Inggris.

- Ikuti urutan unduh sumber lalu cari reaksi lalu potong lalu zoom in lalu tambah teks lalu tayangkan.

- Simpan setiap klip jadi di `~/workspace/instagram-shorts/` dan catat sumber serta timestamp momennya.

- Skill ini hanya payung yang mengatur alur dan memilih alat untuk tiap tahap.

- Detail tiap tahap ada di skill pendampingnya dan jangan kamu duplikasi di sini.

## Pilih alat per kebutuhan

- Pakai transkrip saat momen dicari dari ucapan atau dialog di video panjang.

- Pakai lacak manual saat reaksi sudah terlihat jelas di frame dan timestamp sudah diketahui.

- Pakai edit kode saat potongan dan zoom bisa dirumuskan sebagai perintah yang bisa diulang.

- Pakai editor desktop saat edit butuh timeline visual dan keyframe yang digeser dengan tangan.

- Pakai upscale atau interpolasi hanya saat frame asal memang buram atau gerakannya patah.

- Tanyakan ke user bila lisensi sumber video belum jelas sebelum mengunduh atau memotong.

## Tahap 1 Unduh sumber

- Unduh video sumber hanya dari footage CC atau milik sendiri atau yang user upload.

- Ikuti cara unduh lengkap di `~/workspace/instagram-shorts/clip-workflow.md` dan jangan kamu tulis ulang caranya di sini.

- Daftar lengkap 22 repo alat studio ada di `~/workspace/instagram-shorts/gta6-clip-studio-stack.md`.

- Verifikasi file hasil unduh dengan `ffprobe` sebelum lanjut ke tahap transkrip.

## Tahap 2 Transkrip dan cari momen

- Ubah audio menjadi transkrip SRT bertimestamp untuk mencari momen dari ucapan.

- Perbaiki stempel waktu per kata bila subtitle nanti harus menempel tepat pada ucapan.

- Tandai siapa yang bicara bila video berisi lebih dari satu suara.

- Verifikasi tiap momen kandidat dengan melihat frame di timestamp itu sebelum memotong.

- Detail cara transkrip dan pencarian momen ada di [clip-transcript](~/workspace/custom-skills/clip-transcript/SKILL.md).

## Tahap 3 Lacak dan potong

- Lacak wajah atau objek antarframe untuk zoom in ke reaksi yang sedang terjadi.

- Potong frame vertikal mengikuti subjek agar reaksi tetap di tengah layar.

- Gunakan lacak otomatis hanya bila subjek bergerak jauh di dalam frame.

- Gunakan crop tetap bila subjek diam dan reaksi sudah terlihat penuh.

- Detail cara pelacakan dan pemotongan ada di [clip-tracking](~/workspace/custom-skills/clip-tracking/SKILL.md).

## Tahap 4 Audio

- Bersihkan audio mikrofon yang berisik sebelum mencampur dengan musik.

- Pisahkan vokal dan musik bila suara bicara tertutup lagu latar.

- Jaga volume suara bicara tetap di atas musik di seluruh durasi klip.

- Detail cara membersihkan dan memisahkan audio ada di [clip-audio](~/workspace/custom-skills/clip-audio/SKILL.md).

## Tahap 5 Teks dan subtitle

- Tulis semua teks di layar dalam Bahasa Inggris agar audiens tidak hanya dari Indonesia.

- Edit waktu dan gaya subtitle secara massal bila satu klip memakai banyak baris teks.

- Render subtitle berformat agar tampilannya konsisten di tiap klip.

- Detail cara mengedit dan merender subtitle ada di [clip-subtitles](~/workspace/custom-skills/clip-subtitles/SKILL.md).

## Tahap 6 Susun dan edit akhir

- Susun potongan dengan kode bila urutan klip dan efeknya bisa ditulis sebagai skrip yang bisa diulang.

- Susun potongan di editor timeline bila edit butuh geser manual dan keyframe visual.

- Pilih satu jalur susun per klip dan jangan mencampur keduanya tanpa alasan yang jelas.

- Detail cara menyusun dengan kode ada di [clip-edit-export](~/workspace/custom-skills/clip-edit-export/SKILL.md).

- Detail cara memakai editor desktop ada di [clip-tools-desktop](~/workspace/custom-skills/clip-tools-desktop/SKILL.md).

## Tahap 7 Perhalus dan ekspor

- Perbesar resolusi frame hanya bila sumbernya buram dan hasil perbesarannya terlihat lebih bersih.

- Tambahkan frame perantara hanya bila gerakan di klip terlihat patah.

- Ekspor hasil akhir sebagai MP4 vertikal 1080x1920 dengan audio AAC.

- Ikuti cara ekspor lengkap di [ffmpeg-export](~/workspace/custom-skills/ffmpeg-export/SKILL.md).

- Verifikasi file akhir dengan `ffprobe` untuk resolusi dan durasi dan codec dan ukuran file.

## Status alat di VM ini

- yt-dlp sudah ada di `~/.local/bin/yt-dlp` versi 2026.10.26.

- FFmpeg sudah ada versi 8.1.2.

- OpenCV tidak ada karena venv `/tmp/cvvenv2` hilang saat VM restart dan cv2 juga tidak ada di system python.

- Buat ulang venv OpenCV bila tahap pelacakan membutuhkannya.

- Whisper belum ada karena tidak ada binary maupun modul faster_whisper atau openai-whisper.

- OBS dan Kdenlive dan Shotcut dan OpenCut tidak jalan headless di VM ini karena semuanya alat desktop.

## Aturan edit Zulfan 19 Des 2026 13:17 WIB

- Klip to the point: buang perjalanan dan jeda mati dengan cut/jump cut, target jauh di bawah 3 menit, tapi momen fokus jangan kepotong — cerita dari menuju kejadian sampai selesai tetap utuh.
- Wajib edit sungguhan pakai skill ini + clip-edit-export/hyperframes/short-editing + ffmpeg: cut, zoom in punch ke detail easter egg lalu zoom out, hook/title bila pas. Dilarang pure clip blur-pad tanpa edit.
- Format layar tetap: landscape utuh di tengah 1080x1920, blur atas-bawah, tanpa crop sisi. Zoom dilakukan di dalam area landscape itu (scale/crop dinamis pada foreground), bukan memotong sisi sumber secara permanen.
- Tambahan Zulfan 13:18 WIB: editan lain + tulisan-tulisan (hook title, label momen, teks penegas Inggris) biar tidak hambar. Subtitle Inggris wajib bila video asli tidak ada subtitle-nya (pakai clip-subtitles, ASS/libass); bila sudah ada subtitle in-game/asli, jangan dobel.
- Tambahan Zulfan 13:29 WIB: penjelasan sound bahasa Inggris, bikin naskahnya, tidak full tidak apa-apa pas komen penting saja. Narasi pakai voice tool (Piper en_US / tts-voiceover), audio asli di-duck di bawah narasi, subtitle Inggris sinkron persis dengan kalimat narasi dan waktunya.
- Tambahan Zulfan 13:39 WIB: judul atas (hook title) kasih 1-2 emoticon sesuai isi video (contoh Clown: 😱 kaget + 🤡 badut mengapit judul). Render emoticon warna asli (Noto Color Emoji via PIL embedded_color jadi PNG transparan, overlay ffmpeg di sisi judul selama hook tampil) — jangan sampai jadi kotak kosong/monokrom. Berlaku semua video berikutnya, emoticon dipilih dari isi/momennya, bukan asal tempel.
- Preview dulu ke Zulfan sebelum upload, tiap batch.

## Review rasa

- Selera tidak bisa diunduh dan selera bagus muncul dari latihan terus.

- Selera tahu kapan frame terasa plenger atau janggal dan kapan suara bicara tertutup musik dan kapan lelucon mendarat.

- Cek frame satu per satu setelah klip selesai sebelum kamu menyebutnya jadi.

- Dengarkan suara bicara di atas musik dan perbaiki campuran bila satu kata pun hilang.

- Nilai lelucon tanpa penjelasan tambahan dan buang lelucon yang butuh dijelaskan agar lucu.

- Perbaiki yang janggal lalu render ulang dan ulangi pengecekan dari awal.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for memposting atau menjadwalkan reel klip jadi ke @tenguu_0.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
- Kritik Zulfan 20 Des 2026 12:18 WIB (Princess kepotong): ekor klip wajib sampai momen selesai utuh — sertakan payoff/bukti hasil (menu koleksi/reward/notifikasi) dan beat akhir sampai sumber habis, jangan berhenti di tengah gerakan/pose terakhir. QC wajib cek 2 detik terakhir frame-by-frame sebelum preview; berlaku semua klip.
- Kritik Zulfan 20 Des 2026 12:24 WIB (Princess "when you take a selfie with her" masih ada kelanjutannya): narasi penutup dilarang menjanjikan aksi/payoff yang tidak ditampilkan sesudahnya. Bila sumber tidak punya aksi itu, ganti narasi jadi payoff yang benar-benar terlihat dan tuntas di frame akhir. Cek sumber asli sampai habis (durasi YouTube vs file unduhan + contact sheet 1fps + transkrip) sebelum preview, termasuk klip pasangan dalam batch yang sama.
