# Editor Desktop untuk Klip Video

## Batasan utama

- Keempat alat di skill ini hanya berjalan di komputer desktop dan tidak jalan headless di VM ini.

- Muse tidak bisa menjalankan OpenCut, OBS Studio, Kdenlive, atau Shotcut.

- Muse hanya menyiapkan bahan seperti klip mentah, transkrip, dan daftar timestamp momen.

- User yang menginstal dan mengedit secara manual di komputernya sendiri bila memilih jalur ini.

- Jangan menjanjikan hasil edit otomatis dari alat-alat ini karena prosesnya sepenuhnya manual.

## Siapkan bahan sebelum mengedit

- Kumpulkan rekaman gameplay dan rekaman reaksi bila ada dalam satu folder proyek.

- Siapkan daftar momen dengan timestamp yang diambil dari transkrip yang sudah dibuat Muse.

- Tentukan format akhir sebelum mulai mengedit, yaitu vertikal 1080x1920 untuk Instagram Reels.

- Simpan semua bahan mentah dalam satu folder proyek agar mudah dicari saat mengedit.

## Rekam gameplay dan reaksi dengan OBS Studio

- Arahkan user mengunduh OBS Studio dari obsproject.com dan menginstalnya di komputernya.

- OBS Studio adalah perangkat lunak gratis dan open source untuk merekam layar dan live streaming.

- Minta user membuat satu Scene dengan sumber Game Capture untuk gameplay dan sumber Video Capture Device untuk kamera reaksi.

- Minta user mengatur output recording ke MP4 dengan canvas 1080x1920 untuk klip vertikal.

- Sarankan user merekam gameplay dan reaksi dalam satu sesi agar sinkronisasi audio mudah.

- Ingatkan user memeriksa hasil rekaman sebelum menutup game.

## Edit klip di timeline dengan OpenCut

- Arahkan user membuka OpenCut lewat tautan unduhan di repositori resminya dan menginstalnya di komputernya.

- OpenCut adalah editor video gratis dan open source untuk web, desktop, dan mobile.

- Minta user membuat proyek baru dengan rasio vertikal 9 banding 16 dan resolusi 1080x1920.

- Minta user mengimpor rekaman OBS lalu memotongnya di timeline mengikuti daftar timestamp momen.

- Minta user menaruh momen paling lucu atau paling mengejutkan di detik pertama agar penonton bertahan.

- Sarankan user mengekspor satu klip percobaan dan menontonnya di ponsel sebelum melanjutkan ke klip lain.

## Atur keyframe pada hasil edit akhir dengan Kdenlive

- Arahkan user mengunduh Kdenlive dari kdenlive.org dan menginstalnya di komputernya.

- Kdenlive adalah editor video gratis dan open source berbasis framework MLT dengan efek video frei0r dan efek audio LADSPA.

- Minta user mengimpor hasil edit dari OpenCut ke timeline Kdenlive untuk sentuhan akhir.

- Minta user memakai keyframe untuk menggerakkan zoom, posisi, atau opacity mengikuti aksi di klip.

- Sarankan user memakai keyframe secukupnya agar gerakan terasa halus dan tidak membuat penonton pusing.

- Minta user mengekspor hasil akhir sebagai MP4 1080x1920 sebelum lanjut ke tahap pencampuran trek.

## Campur trek dan terapkan filter dengan Shotcut

- Arahkan user mengunduh Shotcut dari shotcut.org dan menginstalnya di komputernya.

- Shotcut adalah editor video gratis dan open source lintas platform berbasis MLT, Qt 6, dan FFmpeg.

- Minta user membuka proyek akhir di Shotcut bila perlu mencampur beberapa trek video dan audio.

- Minta user menata trek video, trek audio, dan trek teks pada lapis yang terpisah agar mudah diubah.

- Minta user menerapkan filter video seperti koreksi warna, ketajaman, atau vignette dari panel Filters.

- Minta user memeriksa sinkronisasi audio dan video pada tiap trek sebelum mengekspor.

- Minta user mengekspor klip final sebagai MP4 1080x1920 dengan bitrate yang cukup untuk Instagram.

## Serahkan hasil akhir ke user

- Minta user menonton klip final di ponsel dan memastikan teks terbaca serta audio terdengar jelas.

- Minta user memberi tahu bagian yang perlu diubah sebelum klip dijadwalkan atau diunggah.

- Catat perubahan yang diminta user agar revisi berikutnya tidak mengulang kesalahan yang sama.

- Jangan mengunggah klip ke Instagram atau platform lain tanpa persetujuan eksplisit dari user.

## Websites

- [OpenCut](https://github.com/OpenCut-app/OpenCut) for the free and open source video editor used for timeline editing. Carry the repository link into the conversation and verify the download route there.

- [OBS Studio](https://obsproject.com) for the free and open source screen recording and live streaming software. Carry the download link into the conversation and verify the installer for the user operating system there.

- [Kdenlive](https://kdenlive.org) for the free and open source video editor used for keyframe work. Carry the download link into the conversation and verify the installer for the user operating system there.

- [Shotcut](https://www.shotcut.org/download/) for the free and open source cross platform video editor used for track mixing and filters. Carry the download link into the conversation and verify the installer for the user operating system there.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
