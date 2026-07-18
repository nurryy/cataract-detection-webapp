from flask import Flask, render_template, request, jsonify
from model import my_model
import numpy as np
from PIL import Image
import io, base64, hashlib
import cv2


app = Flask(__name__)

# Load model sekali saja
model = my_model()

# --- Fungsi preprocessing gambar (SAMA seperti training) ---
def preprocess_image(img):
    img = img.convert("RGB").resize((224, 224))
    img = np.array(img) / 255.0
    img = np.expand_dims(img, axis=0)
    return img

def is_eye_image(pil_image):
    cv_img = np.array(pil_image.convert('RGB'))
    gray = cv2.cvtColor(cv_img, cv2.COLOR_RGB2GRAY)
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
    eyes = eye_cascade.detectMultiScale(gray, 1.1, 4)
    return len(eyes) > 0

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/api/deteksi', methods=['POST'])
def api_deteksi():
    try:
        image = None

        # --- Cek apakah file diupload atau dari kamera (base64) ---
        if 'file' in request.files:
            file = request.files['file']
            if file.filename == '':
                return jsonify({"status": "invalid", "message": "Nama file kosong."})
            image = Image.open(file.stream).convert("RGB")
        elif request.is_json and 'image' in request.json:
            img_data = request.json['image']
            img_data = base64.b64decode(img_data.split(',')[1])
            image = Image.open(io.BytesIO(img_data)).convert("RGB")
        else:
            return jsonify({"status": "invalid", "message": "Gambar tidak ditemukan."})
        
         # --- Tambahan: cek apakah gambar berisi mata ---
        if not is_eye_image(image):
            print(" Gambar tidak berisi mata — ditolak sebelum prediksi.")
            return jsonify({
                "status": "invalid",
                "prediksi": "Tidak valid",
                "confidence": 0,
                #"pesan": "Gambar tidak dikenali sebagai gambar mata. Silakan unggah foto mata yang jelas."
            }), 400


        # --- Print hash gambar untuk debugging ---
        img_bytes = io.BytesIO()
        image.save(img_bytes, format='PNG')
        img_hash = hashlib.md5(img_bytes.getvalue()).hexdigest()
        print("Hash gambar:", img_hash)

        # --- Validasi dasar gambar berdasarkan kecerahan ---
        np_img = np.array(image.resize((224, 224))) / 255.0
        mean_brightness = np.mean(np_img)
        std_brightness = np.std(np_img)
        print(f"Mean brightness: {mean_brightness:.3f}, Std: {std_brightness:.3f}")

        # Jika gambar terlalu gelap, terlalu terang, atau datar → invalid
        if mean_brightness < 0.15 or mean_brightness > 0.85 or std_brightness < 0.05:
            print("Gambar tidak valid untuk prediksi (bukan gambar mata).")
            return jsonify({
                "status": "invalid",
                "prediksi": "Tidak valid",
                "confidence": 0,
             #   "pesan": "Gambar tidak dikenali sebagai gambar mata. Silakan unggah foto mata yang jelas."
            }), 400

        # --- Preprocess dan prediksi ---
        img_array = preprocess_image(image)
        pred = model.predict(img_array)[0][0]
        print("Nilai prediksi mentah:", pred)

        # --- Tentukan label & confidence ---
        label = "Katarak" if pred < 0.5 else "Normal"
        confidence = (1 - pred) * 100 if label == "Katarak" else pred * 100

        print(f"Hasil akhir: {label} ({confidence:.2f}%)")
        hasil_text = f"Gambar ini terdeteksi sebagai {label} dengan keyakinan {confidence:.2f}%."
        print("Nilai piksel rata-rata:", np.mean(img_array))

        return jsonify({
            "status": "ok",
            "prediksi": label,
            "confidence": round(float(confidence), 2),
            "pesan": hasil_text
        })

    except Exception as e:
        print("Error:", e)
        return jsonify({"status": "error", "message": str(e)})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
