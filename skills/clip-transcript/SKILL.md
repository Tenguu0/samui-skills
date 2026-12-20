# Transkripsi dan Diarization Klip Video

## Kapan memakai skill ini

- Gunakan skill ini saat kamu perlu mengubah ucapan di video menjadi teks bertimestamp untuk mencari momen klip.

- Skill ini melengkapi alur di `~/workspace/instagram-shorts/clip-workflow.md` dan tidak menggantikan langkah download, verifikasi frame, dan potong di sana.

- Hasil akhirnya berupa file SRT plus daftar segmen per pembicara yang siap dipakai untuk memilih potongan klip.

## Siapkan audio

- Ekstrak audio dari video ke WAV mono 16 kHz dengan `ffmpeg` sebelum memakai tool apa pun di skill ini.

- Perintahnya adalah `ffmpeg -i video.mp4 -vn -ac 1 -ar 16000 audio.wav` dan simpan audio itu di folder kerja klip.

- Periksa durasi audio dengan `ffprobe audio.wav` bila kamu ragu apakah file yang diekstrak sudah lengkap.

## Instalasi dan status di VM ini

- Whisper belum terinstal di VM ini pada 21 Nov 2026 karena tidak ada binary `whisper` dan tidak ada modul `faster_whisper` maupun `openai-whisper`.

- Semua langkah instalasi di skill ini belum teruji di VM ini jadi jalankan instalasi dulu dan uji dengan satu file audio pendek sebelum mengklaim tool siap.

- Pasang tool Python di virtual environment baru dengan `python3 -m venv venv` lalu aktifkan dengan `source venv/bin/activate` karena system pip diblokir oleh PEP 668.

- Pilihan paling ringan adalah `pip install faster-whisper` sesuai alur di `clip-workflow.md` dan pilihan ini juga belum teruji di VM ini.

- Pilihan resmi OpenAI adalah `pip install -U openai-whisper` dan pilihan ini menarik PyTorch sehingga unduhannya besar.

- whisper.cpp butuh build dari source dengan cmake dan langkahnya ada di section tersendiri di bawah.

## Transkripsi dengan Whisper

- Jalankan `whisper audio.wav --model turbo` untuk transkrip dan ganti model bila kamu perlu akurasi lebih tinggi.

- Tambahkan `--language Indonesian` atau `--language English` saat bahasa audio sudah diketahui agar deteksi bahasa tidak salah.

- Tambahkan `--task translate` bersama model multilingual seperti `medium` bila kamu ingin menerjemahkan ucapan non Inggris ke Inggris karena model `turbo` tidak mendukung tugas translate.

- Pilih model dari daftar `tiny`, `base`, `small`, `medium`, `large`, dan `turbo` dengan tradeoff kecepatan dan akurasi yang makin besar dari `tiny` ke `large`.

- Simpan hasil sebagai SRT dengan menambahkan `--output_format srt` pada perintah yang sama.

- Jalankan `whisper --help` untuk melihat semua opsi bila perintah di atas tidak cocok dengan kebutuhanmu.

## Transkripsi lokal dengan whisper.cpp

- whisper.cpp adalah implementasi C dan C++ tanpa dependensi Python dan cocok bila kamu ingin transkripsi offline yang ringan di CPU.

- Branch default repo ini adalah `master` bukan `main` sehingga alamat README dan clone memakai `master`.

- Unduh model format ggml dengan `sh ./models/download-ggml-model.sh base.en` setelah masuk ke folder repo.

- Build proyek dengan `cmake -B build` lalu `cmake --build build -j --config Release` dan kedua perintah ini belum teruji di VM ini.

- Transkrip file WAV 16 bit dengan `./build/bin/whisper-cli -f audio.wav` dan pastikan audio sudah 16 kHz mono sebelum menjalankan perintah ini.

- Tambahkan `-m models/ggml-base.en.bin` bila kamu memakai model lain dan tambahkan `-l id` atau `-l en` untuk mengunci bahasa.

- Model `tiny` butuh sekitar 75 MiB disk dan model `base` sekitar 142 MiB sehingga mulai dari `base.en` untuk klip berbahasa Inggris dan `base` untuk klip multibahasa.

## Perbaiki timestamp dengan stable-ts

- stable-ts memperbaiki timestamp Whisper sampai tingkat kata dan mengelompokkan ulang segmen berdasarkan tanda baca dan jeda bicara.

- Pengembangan repo ini dijeda tanpa batas waktu menurut catatan di README sehingga pakai versi terakhir yang terbit dan jangan berharap ada perbaikan baru.

- Pasang dengan `pip install -U stable-ts` di virtual environment yang sama dan langkah ini belum teruji di VM ini.

- Jalankan dari Python dengan `stable_whisper.load_model('base')` lalu `model.transcribe('audio.mp3')` dan simpan dengan `result.to_srt_vtt('audio.srt')`.

- Jalankan dari CLI dengan `stable-ts audio.mp3 -o audio.srt` bila kamu tidak perlu skrip Python.

- Biarkan timestamp per kata tetap aktif karena `word_timestamps` bernilai True secara default dan jangan matikan opsi ini bila kamu butuh potongan yang presisi.

- Pakai varian `pip install -U stable-ts-whisperless` bila kamu sudah punya Whisper dari sumber lain dan tidak ingin stable-ts menarik dependensi Whisper lagi.

## Diarization dengan pyannote.audio

- pyannote.audio menjawab siapa bicara dan kapan dengan pipeline speaker diarization dan hasilnya berupa daftar segmen berlabel pembicara.

- Pasang dengan `pip install pyannote.audio` dan pastikan `ffmpeg` sudah ada karena decoding audio membutuhkannya.

- Buka halaman model `pyannote/speaker-diarization-community-1` di HuggingFace dan terima syarat penggunaannya sebelum mengunduh model.

- Buat access token HuggingFace di halaman token dan simpan token itu sebagai environment variable di sesi kerjamu dan jangan pernah menempel token itu di chat, file skill, atau log.

- Muat pipeline dengan `Pipeline.from_pretrained("pyannote/speaker-diarization-community-1", token=os.environ["HF_TOKEN"])` dan baca token dari environment variable.

- Jalankan pipeline pada file audio yang sama dengan `pipeline("audio.wav")` lalu baca `output.speaker_diarization` sebagai daftar segmen dengan waktu mulai, waktu selesai, dan label pembicara.

- Varian premium `pyannote/speaker-diarization-precision-2` berjalan di server pyannoteAI dan butuh API key dari dashboard pyannoteAI sehingga pakai varian community-1 dulu untuk kebutuhan gratis.

## Gabungkan transkrip dan diarization

- Samakan kedua hasil pada sumbu waktu yang sama karena transkrip dan diarization sama-sama memakai detik dari awal audio.

- Cocokkan tiap segmen transkrip dengan label pembicara yang tumpang tindih paling lama pada rentang waktu segmen itu.

- Tulis hasil gabungan sebagai daftar baris berisi waktu mulai, waktu selesai, pembicara, dan teks agar mudah dicari momennya.

- Bila label pembicara berubah di tengah kalimat, pecah segmen transkrip di titik pergantian pembicara itu.

- Bila audio hanya berisi satu pembicara seperti narasi gameplay, lewati diarization dan pakai transkrip saja.

## Cari momen dan potong klip

- Cari kata kunci lucu, kaget, atau momen terkenal di teks gabungan dan catat timestamp awal tiap kandidat.

- Verifikasi tiap kandidat dengan mengambil satu frame di timestamp itu memakai `ffmpeg` sebelum memotong karena timestamp transkrip hanya perkiraan.

- Ikuti langkah potong dan render vertikal 1080x1920 di `clip-workflow.md` dan jangan duplikasi perintah potong di skill ini.

- Simpan SRT dan daftar segmen pembicara di folder kerja klip yang sama agar cron klip harian atau sesi berikutnya bisa memakai ulang.

## Websites

- [Whisper](https://github.com/openai/whisper) for model ucapan ke teks resmi OpenAI dan perintah CLI transkripsi. Bawa perintah dan nama model dari README ke tugas dan verifikasi opsi dengan `whisper --help` setelah instalasi.

- [whisper.cpp](https://github.com/ggml-org/whisper.cpp) for transkripsi lokal ringan berbasis C dan C++ tanpa PyTorch. Bawa langkah build cmake dan perintah `whisper-cli` dari README dan ingat branch default repo ini adalah `master`.

- [stable-ts](https://github.com/jianfch/stable-ts) for perbaikan timestamp Whisper sampai tingkat kata dan ekspor SRT. Bawa pola Python `load_model` dan `to_srt_vtt` dari README dan ingat pengembangan repo ini sedang dijeda.

- [pyannote.audio](https://github.com/pyannote/pyannote-audio) for pipeline speaker diarization dan contoh pemakaian model community-1. Bawa pola `Pipeline.from_pretrained` dari README dan verifikasi syarat model serta token HuggingFace sebelum mengunduh.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
