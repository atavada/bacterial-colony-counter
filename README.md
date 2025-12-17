# Penghitung Koloni Bakteri Otomatis

Web application berbasis Flask untuk menghitung koloni bakteri pada petri dish secara otomatis menggunakan teknologi Digital Image Processing.

## Fitur

- Upload gambar petri dish (PNG, JPG, JPEG)
- Deteksi otomatis area petri dish (ROI)
- Filtering multi-parameter (area & circularity)
- Visualisasi 4-panel proses deteksi
- Statistik hasil deteksi lengkap
- Download hasil analisis
- Interface responsif dan user-friendly

## Teknologi

- **Backend:** Python, Flask, OpenCV, NumPy, Matplotlib
- **Frontend:** HTML5, CSS3, JavaScript

## Instalasi

### 1. Clone atau Download Repository

```bash
cd flask_app
```

### 2. Buat Virtual Environment (Opsional tapi Direkomendasikan)

```bash
python -m venv venv

# Aktivasi di macOS/Linux
source venv/bin/activate

# Aktivasi di Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Jalankan Aplikasi

```bash
python app.py
```

### 5. Akses Aplikasi

Buka browser dan akses:

```
http://localhost:5000
```

## Struktur Direktori

```
flask_app/
├── app.py                  # Flask application
├── requirements.txt        # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css      # Styling
│   ├── uploads/           # Folder untuk gambar upload
│   └── results/           # Folder untuk hasil deteksi
└── templates/
    ├── index.html         # Halaman upload
    ├── result.html        # Halaman hasil
    └── about.html         # Halaman tentang
```

## Cara Penggunaan

1. Klik area upload atau drag & drop gambar petri dish
2. Preview gambar akan muncul
3. Klik tombol "Analisis Gambar"
4. Tunggu proses deteksi selesai
5. Lihat hasil deteksi koloni bakteri
6. Download hasil jika diperlukan

## Algoritma Deteksi

1. **Input Image** - Membaca citra digital
2. **Pre-processing** - Grayscale & Gaussian Blur
3. **ROI Detection** - Hough Circle Transform
4. **Segmentation** - Otsu's Thresholding
5. **Morphological Operations** - Opening & Closing
6. **Feature Extraction** - findContours
7. **Filtering** - Area & Circularity Filter
8. **Visualization** - Kontur & statistik

## Parameter Deteksi

- **MIN_AREA:** 50 px² (luas minimum)
- **MAX_AREA:** 10000 px² (luas maksimum)
- **MIN_CIRCULARITY:** 0.4 (threshold kebulatan)
- **Gaussian Kernel:** 5x5
- **Morphology Kernel:** 3x3

## Troubleshooting

### Error: ModuleNotFoundError

```bash
pip install -r requirements.txt
```

### Error: Port already in use

Edit `app.py` dan ubah port:

```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Gambar tidak terdeteksi

- Pastikan gambar memiliki kontras yang baik
- Petri dish harus terlihat jelas
- Format gambar PNG, JPG, atau JPEG

## Lisensi

Project ini dibuat untuk keperluan tugas akhir mata kuliah Pengolahan Citra.

## Kontak

Tahun: 2025 - Ardha Ardhana Putra Agustavada
Framework: Flask + OpenCV
