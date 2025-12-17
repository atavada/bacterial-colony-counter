from flask import Flask, render_template, request, redirect, url_for, flash
import cv2
import numpy as np
import os
from werkzeug.utils import secure_filename
import matplotlib
matplotlib.use('Agg')  # Backend non-GUI untuk server
import matplotlib.pyplot as plt

app = Flask(__name__)
app.secret_key = 'bacteria_colony_counter_secret_key'

# Konfigurasi
UPLOAD_FOLDER = 'static/uploads'
RESULT_FOLDER = 'static/results'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['RESULT_FOLDER'] = RESULT_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

def allowed_file(filename):
    """Cek apakah file yang diupload memiliki ekstensi yang diperbolehkan"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def detect_bacteria_colonies(image_path):
    """
    Fungsi untuk mendeteksi koloni bakteri dari citra
    Returns: (total_bacteria, result_image_path, stats)
    """
    # Membaca citra
    image = cv2.imread(image_path)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Pre-processing
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Deteksi ROI petri dish
    circles = cv2.HoughCircles(blur, cv2.HOUGH_GRADIENT, dp=1, minDist=100,
                              param1=50, param2=30, minRadius=200, maxRadius=0)
    
    mask = np.zeros(gray.shape, dtype=np.uint8)
    
    if circles is not None:
        circles = np.uint16(np.around(circles))
        circle = circles[0][0]
        center_x, center_y, radius = circle[0], circle[1], circle[2]
        cv2.circle(mask, (center_x, center_y), int(radius * 0.95), 255, -1)
    else:
        mask = np.ones(gray.shape, dtype=np.uint8) * 255
    
    # Segmentation: Otsu's Thresholding
    _, thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    thresh = cv2.bitwise_and(thresh, thresh, mask=mask)
    
    # Morphological Operations
    kernel = np.ones((3, 3), np.uint8)
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
    closing = cv2.morphologyEx(opening, cv2.MORPH_CLOSE, kernel, iterations=2)
    
    # Feature Extraction & Counting
    contours, _ = cv2.findContours(closing, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Parameter filtering
    MIN_AREA = 50
    MAX_AREA = 10000
    MIN_CIRCULARITY = 0.4
    
    valid_contours = []
    for cnt in contours:
        area = cv2.contourArea(cnt)
        
        if area < MIN_AREA or area > MAX_AREA:
            continue
        
        perimeter = cv2.arcLength(cnt, True)
        if perimeter == 0:
            continue
        circularity = 4 * np.pi * area / (perimeter ** 2)
        
        if circularity > MIN_CIRCULARITY:
            valid_contours.append(cnt)
    
    total_bacteria = len(valid_contours)
    
    # Visualisasi hasil
    result_image = image_rgb.copy()
    
    for cnt in valid_contours:
        (x, y), radius = cv2.minEnclosingCircle(cnt)
        center = (int(x), int(y))
        radius = int(radius)
        
        cv2.circle(result_image, center, radius, (0, 255, 0), 2)
        cv2.circle(result_image, center, 2, (255, 0, 0), -1)
    
    cv2.putText(result_image, f'Total: {total_bacteria} colonies', 
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
    
    # Simpan hasil visualisasi
    filename = os.path.basename(image_path)
    result_filename = f'result_{filename}'
    result_path = os.path.join(app.config['RESULT_FOLDER'], result_filename)
    
    # Buat figure dengan 4 panel
    plt.figure(figsize=(18, 5))
    
    plt.subplot(1, 4, 1)
    plt.imshow(image_rgb)
    plt.title('Citra Asli')
    plt.axis('off')
    
    plt.subplot(1, 4, 2)
    plt.imshow(thresh, cmap='gray')
    plt.title('Hasil Thresholding + Mask')
    plt.axis('off')
    
    plt.subplot(1, 4, 3)
    plt.imshow(closing, cmap='gray')
    plt.title('Hasil Morfologi')
    plt.axis('off')
    
    plt.subplot(1, 4, 4)
    plt.imshow(result_image)
    plt.title(f'Hasil Deteksi ({total_bacteria} Koloni)')
    plt.axis('off')
    
    plt.tight_layout()
    plt.savefig(result_path, dpi=100, bbox_inches='tight')
    plt.close()
    
    # Statistik
    stats = {
        'total_contours': len(contours),
        'valid_contours': total_bacteria,
        'filtered_out': len(contours) - total_bacteria
    }
    
    return total_bacteria, result_filename, stats

@app.route('/')
def index():
    """Halaman utama untuk upload gambar"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle upload dan proses deteksi"""
    if 'file' not in request.files:
        flash('Tidak ada file yang dipilih', 'error')
        return redirect(request.url)
    
    file = request.files['file']
    
    if file.filename == '':
        flash('Tidak ada file yang dipilih', 'error')
        return redirect(url_for('index'))
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Proses deteksi
            total_bacteria, result_filename, stats = detect_bacteria_colonies(filepath)
            
            return render_template('result.html',
                                 total_bacteria=total_bacteria,
                                 original_image=filename,
                                 result_image=result_filename,
                                 stats=stats)
        except Exception as e:
            flash(f'Error saat memproses gambar: {str(e)}', 'error')
            return redirect(url_for('index'))
    else:
        flash('Format file tidak didukung. Gunakan PNG, JPG, atau JPEG', 'error')
        return redirect(url_for('index'))

@app.route('/about')
def about():
    """Halaman tentang aplikasi"""
    return render_template('about.html')

if __name__ == '__main__':
    # Pastikan folder upload dan result ada
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(RESULT_FOLDER, exist_ok=True)
    
    app.run(debug=True, host='0.0.0.0', port=5001)
