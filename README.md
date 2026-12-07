# VideoToAscii 🎬📟

Alat berbasis Python untuk mengonversi file video menjadi animasi seni **ASCII** (*ASCII Art*) yang dapat diputar langsung di dalam terminal. Proyek ini memanfaatkan pemrosesan frame video untuk merender karakter ASCII secara *real-time* sesuai dengan rasio aspek dan kecepatan (*frame rate*) video aslinya.

## ✨ Fitur Utama

- **Dukungan Multi-Format Video:** Mengonversi berbagai format file video populer seperti `.mp4`, `.avi`, `.mov`, dan lainnya menjadi animasi ASCII.
- **Sinkronisasi FPS Asli:** Kecepatan pemutaran animasi otomatis menyesuaikan dengan FPS (*Frames Per Second*) asli video agar gerakan tetap natural.
- **Kustomisasi Lebar & Durasi:** Pengguna dapat mengatur lebar output karakter ASCII dan durasi video yang ingin diputar.
- **Responsif terhadap Ukuran Terminal:** Mendukung penyesuaian dimensi tampilan agar pas di berbagai ukuran jendela terminal.

## 🛠️ Teknologi & Pustaka yang Digunakan

- [Python 3.6+](https://www.python.org/) – Bahasa pemrograman utama
- [OpenCV (`opencv-python`)](https://opencv.org/) – Membaca dan mengekstrak setiap frame dari file video
- [Pillow (`PIL`)](https://python-pillow.org/) – Mengubah ukuran (*resize*) serta mengonversi gambar ke skala abu-abu (*grayscale*)
- [NumPy](https://numpy.org/) – Pemrosesan array piksel gambar secara cepat dan efisien

## 🚀 Cara Instalasi & Menjalankan

Ikuti langkah-langkah berikut untuk menyiapkan dan menjalankan proyek ini di komputer Anda:

### 1. Prasyarat
Pastikan **Python 3.6 atau versi lebih baru** beserta `pip` sudah terinstal di sistem Anda.

### 2. Clone Repositori
```bash
git clone [https://github.com/fikriandarlan/VideoToAscii.git](https://github.com/fikriandarlan/VideoToAscii.git)
cd VideoToAscii
```

### 3. Instal Dependensi
Instal seluruh pustaka yang dibutuhkan menggunakan `pip`:
```bash
pip install -r requirements.txt
```
*(Atau instal secara manual: `pip install opencv-python pillow numpy`)*

### 4. Jalankan Program
Jalankan skrip utama melalui terminal dan masukkan path video yang ingin dikonversi:
```bash
python main.py
```
*(Sesuaikan `main.py` dengan nama file skrip utama di dalam repositori Anda)*

## 💡 Tips Penggunaan

- Untuk hasil visual terbaik, perkecil ukuran font (*zoom out*) pada jendela terminal Anda agar resolusi karakter ASCII terlihat lebih detail dan tajam.
- Gunakan terminal modern seperti **Windows Terminal**, **iTerm2**, atau **GNOME Terminal** yang mendukung kecepatan *refresh* tinggi untuk meminimalkan kedipan (*flickering*) saat animasi berjalan.

## 📂 Struktur Proyek

```text
VideoToAscii/
├── main.py              # Skrip utama konversi dan pemutar video ASCII
├── requirements.txt     # Daftar dependensi pustaka Python
└── README.md            # Dokumentasi proyek
```

## 👤 Pembuat
**Fikri Andarlan**
- GitHub: [@fikriandarlan](https://github.com/fikriandarlan)

**Fikri Andarlan**
- GitHub: [@fikriandarlan](https://github.com/fikriandarlan)
