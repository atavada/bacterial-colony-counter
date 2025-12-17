#!/bin/bash

# Script untuk menjalankan aplikasi Flask Bacteria Colony Counter

# Warna untuk output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}=== Penghitung Koloni Bakteri Otomatis ===${NC}"
echo ""

# Cek apakah virtual environment ada
if [ ! -d "../.venv" ]; then
    echo "Virtual environment tidak ditemukan. Membuat virtual environment..."
    cd ..
    python3 -m venv .venv
    cd flask_app
fi

# Aktifkan virtual environment
echo -e "${GREEN}Mengaktifkan virtual environment...${NC}"
source ../.venv/bin/activate

# Install dependencies jika belum
echo -e "${GREEN}Memeriksa dependencies...${NC}"
pip install -q -r requirements.txt

# Jalankan aplikasi
echo ""
echo -e "${GREEN}Menjalankan aplikasi Flask...${NC}"
echo -e "${BLUE}Aplikasi akan berjalan di: http://localhost:5001${NC}"
echo -e "${BLUE}Tekan CTRL+C untuk menghentikan aplikasi${NC}"
echo ""

python app.py
