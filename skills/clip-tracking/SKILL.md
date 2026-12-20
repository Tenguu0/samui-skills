# Pelacakan Wajah dan Objek untuk Klip Video

## Siapkan lingkungan

- Periksa dulu apakah OpenCV sudah terpasang di VM ini dengan menjalankan `python3 -c "import cv2"` sebelum menulis skrip apa pun.

- OpenCV TIDAK ADA di VM ini saat skill ini ditulis karena venv `/tmp/cvvenv2` hilang saat VM restart dan `cv2` tidak ada di system python.

- Buat ulang venv dengan `python3 -m venv /tmp/cvvenv2` lalu pasang paketnya dengan `/tmp/cvvenv2/bin/pip install opencv-contrib-python-headless numpy pillow`.

- Cara buat ulang venv di atas BELUM TERUJI di kondisi VM sekarang jadi uji impor `cv2` lagi setelah instalasi selesai sebelum melanjutkan.

- Pasang Supervision dengan `pip install supervision` di Python 3.9 atau yang lebih baru bila kamu butuh overlay deteksi dan anotasi.

- Pasang Norfair dengan `pip install norfair` bila kamu butuh pelacakan multi objek antarframe dan tambah `[video]` bila kamu butuh helper video berbasis OpenCV.

- Instalasi Supervision dan Norfair BELUM TERUJI di VM ini jadi catat hasil ujimu sendiri sebelum memakai keduanya untuk klip nyata.

- Minta persetujuan user sebelum memasang paket apa pun dan jangan pernah mengunduh tarball besar dari repo OpenCV.

## Pilih target di frame pertama

- Buka video sumber dengan `cv2.VideoCapture` dan baca frame pertama sebelum memilih target apa pun.

- Pilih satu target yang jelas seperti wajah karakter atau momen reaksi karena tracker mengikuti satu kotak pembatas dalam satu waktu.

- Deteksi wajah dengan Haar cascade lewat `cv2.CascadeClassifier` dan `detectMultiScale` bila kamu butuh cara cepat tanpa model tambahan.

- Pakai YuNet lewat `cv2.FaceDetectorYN` bila kamu butuh deteksi wajah yang lebih akurat dan sudah punya file model ONNX miliknya.

- Pakai detektor objek seperti YOLO bila targetmu bukan wajah dan teruskan hasil deteksinya sebagai kotak pembatas awal.

- Catat koordinat kotak awal sebagai `x y w h` dan pakai kotak itu untuk menginisialisasi tracker.

## Lacak target antarframe

- Buat tracker dengan `cv2.legacy.TrackerCSRT_create` bila kamu utamakan akurasi dan `cv2.legacy.TrackerKCF_create` bila kamu utamakan kecepatan.

- Pakai `cv2.legacy.TrackerMOSSE_create` hanya bila kecepatan jauh lebih penting daripada akurasi karena hasilnya paling kurang akurat.

- Tracker legacy di atas butuh paket contrib jadi pastikan kamu memasang `opencv-contrib-python-headless` bukan paket OpenCV biasa.

- Inisialisasi tracker sekali dengan `tracker.init(frame, bbox)` lalu panggil `tracker.update(frame)` di tiap frame berikutnya.

- Periksa nilai kembalian `update` di tiap frame dan anggap target hilang bila nilainya False.

- Jalankan ulang deteksi tiap 30 frame atau setiap kali tracker gagal lalu inisialisasi ulang tracker dengan kotak baru.

- Pakai Norfair bila kamu melacak beberapa objek sekaligus karena Norfair memberi tiap objek ID yang tetap antarframe.

- Buat objek Norfair dengan `Tracker(distance_function="euclidean", distance_threshold=20)` dan teruskan daftar `Detection` dari tiap frame ke `tracker.update`.

- Ambil titik tengah kotak pembatas sebagai `Detection` Norfair bila detektormu hanya memberi kotak dan bukan titik.

## Buat crop vertikal yang mengikuti target

- Hitung titik tengah kotak terlacak di tiap frame dan jadikan titik itu pusat jendela crop vertikal.

- Ambil jendela crop 9 banding 16 dari frame landscape lalu ubah ukurannya ke 1080x1920 dengan `cv2.resize`.

- Perkecil jendela crop bila kamu mau zoom in dan perbesar jendelanya bila kamu mau zoom out karena ukuran jendela menentukan besar subjek di hasil akhir.

- Jaga jendela crop tetap di dalam frame dengan membatasi nilai x dan y minimum dan maksimum sebelum memotong.

- Tulis tiap frame hasil crop ke `cv2.VideoWriter` dengan fourcc `mp4v` dan fps yang sama dengan video sumber.

- Lepaskan `VideoCapture` dan `VideoWriter` dengan `release` setelah loop selesai supaya file output tidak rusak.

## Haluskan gerakan crop

- Ratakan posisi pusat crop dengan rata-rata bergerak dari beberapa frame terakhir supaya hasil tidak bergetar.

- Batasi pergeseran pusat crop per frame ke beberapa piksel saja supaya gerakan kamera terasa halus dan sinematik.

- Kunci posisi crop saat target diam dan biarkan pusat bergerak hanya saat target berpindah cukup jauh.

- Uji hasil pada klip pendek dulu sebelum merender video penuh karena jitter kecil terlihat jelas di layar vertikal.

## Gambar overlay pelacakan

- Gambar kotak dan ID di frame pratinjau dengan `sv.BoxAnnotator` dari Supervision sebelum merender hasil akhir.

- Ubah hasil detektor menjadi `sv.Detections` lewat konektor seperti `from_ultralytics` bila detektormu berasal dari Ultralytics YOLO.

- Pakai `draw_tracked_objects` dari Norfair bila kamu memakai Norfair supaya ID tiap objek terlihat di tiap frame.

- Simpan pratinjau beranotasi sebagai file terpisah dan jangan menimpa video sumber.

## Verifikasi hasil

- Periksa frame awal tengah dan akhir hasil render dan pastikan target tetap di dalam frame di ketiganya.

- Periksa durasi dan fps file output dan bandingkan dengan video sumber sebelum menyerahkan klip ke user.

- Simpan skrip dan parameter crop di samping file output supaya klip yang sama bisa dibuat ulang tanpa menebak angka.

## Websites

- [OpenCV](https://github.com/opencv/opencv) for pelacakan dan pemotongan video berbasis `cv2`.

- [Supervision](https://github.com/roboflow/supervision) for overlay pelacakan dan anotasi deteksi.

- [Norfair](https://github.com/tryolabs/norfair) for pelacakan multi objek antarframe dengan ID tetap.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
