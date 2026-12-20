# Bersihkan Audio dan Pisahkan Vokal untuk Klip Video

## Status instalasi

- DeepFilterNet dan Demucs belum terpasang di VM ini dan semua perintah di skill ini belum teruji di VM ini.
- Pasang dan uji satu alat dulu pada satu file audio pendek sebelum memproses klip yang sebenarnya.
- Jangan mengunduh model DeepFilterNet tanpa persetujuan user karena ukuran unduhannya besar.

## Pilih alat yang tepat

- Pakai DeepFilterNet untuk menghilangkan noise mikrofon dari suara bicara seperti desis kipas dan dengung ruangan.
- Pakai Demucs untuk memisahkan vokal dari drum bass dan musik lain saat suara bicara tertutup musik.
- Pisahkan dulu dengan Demucs bila suara bicara tertutup musik lalu bersihkan hasil vokal dengan DeepFilterNet.
- Bersihkan langsung dengan DeepFilterNet bila audionya hanya suara bicara berisik tanpa musik yang menonjol.

## Siapkan audio sumber

- Ekstrak audio dari video klip dengan ffmpeg sebelum memprosesnya dengan salah satu alat.

```bash
ffmpeg -i clip.mp4 -vn -ac 1 -ar 48000 audio.wav
```

- Simpan salinan audio asli dan jangan pernah menimpa file sumber.
- Periksa durasi dan isi audio dengan memutar sebentar sebelum memproses file panjang.
- Potong audio ke bagian klip yang dipakai saja bila file sumbernya panjang.

## Instal dan pakai DeepFilterNet

- Pasang torch dan torchaudio dari halaman PyTorch sebelum memasang DeepFilterNet.
- Pasang paket Python DeepFilterNet dengan pip.

```bash
pip install deepfilternet
```

- Unduh model DeepFilterNet saat pertama kali dipakai karena model tidak ikut dalam paket pip.
- Minta persetujuan user sebelum mengunduh model karena ukuran unduhannya besar.
- Bersihkan satu file audio dengan perintah `deepFilter`.

```bash
deepFilter path/to/noisy_audio.wav --output-dir out
```

- Tambahkan flag `--pf` untuk postfilter yang meredam lebih kuat bagian yang sangat berisik.
- Pakai binary `deep-filter` bila kamu tidak mau memakai Python dan hanya butuh file wav 48 kHz.

```bash
deep-filter audio-file.wav -o out --pf
```

- Pilih model DeepFilterNet2 bila kamu tidak menentukan model lain karena itu model bawaan perintah di atas.
- Periksa hasil dengan mendengarkan awal tengah dan akhir file keluaran sebelum memakai file itu di klip.

## Instal dan pakai Demucs

- Pasang Python 3.8 atau yang lebih baru sebelum memasang Demucs.
- Pasang torch sebagai prasyarat karena Demucs berjalan di atas torch.
- Pasang Demucs dengan pip.

```bash
python3 -m pip install -U demucs
```

- Ketahui bahwa repo asli Demucs di facebookresearch sudah tidak dirawat dan perbaikan penting pindah ke fork adefossez.
- Pisahkan vokal dari sisa campuran dengan opsi dua stem saat kamu hanya butuh vokal bersih.

```bash
demucs --two-stems=vocals myfile.mp3
```

- Cari file `vocals.wav` di folder hasil di bawah `separated/htdemucs/nama-trek`.
- Pisahkan ke empat stem bila kamu butuh drum bass dan musik lain secara terpisah.

```bash
demucs myfile.mp3
```

- Pakai model `htdemucs_ft` bila kamu mau kualitas sedikit lebih baik dan rela menunggu sekitar empat kali lebih lama.
- Paksa pemrosesan CPU dengan flag `-d cpu` bila GPU tidak tersedia atau memori GPU habis.
- Ketahui bahwa pemrosesan CPU memakan waktu sekitar 1.5 kali durasi trek.
- Simpan hasil sebagai mp3 dengan flag `--mp3` bila keluaran wav terlalu besar untuk kebutuhanmu.
- Periksa hasil dengan mendengarkan `vocals.wav` dan pastikan suara bicara tidak bocor ke stem musik secara berlebihan.

## Gabungkan audio hasil olahan ke video

- Gabungkan audio hasil olahan ke video dengan ffmpeg dan salin video tanpa encoding ulang.

```bash
ffmpeg -i clip.mp4 -i audio-bersih.wav -map 0:v -map 1:a -c:v copy -shortest clip-bersih.mp4
```

- Periksa sinkronisasi dengan memutar awal dan akhir klip hasil gabungan.
- Naikkan volume vokal hasil pisah bila terdengar jauh lebih pelan dari musik aslinya.
- Simpan klip akhir sebagai file baru dan biarkan klip asli tetap utuh.

## Websites

- [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) for perintah instalasi dan pemakaian pembersih noise.
- [Demucs](https://github.com/facebookresearch/demucs) for perintah instalasi dan pemakaian pemisah stem.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
