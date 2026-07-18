# model.py
import tensorflow as tf
from functools import lru_cache
import os

@lru_cache(maxsize=1)
def my_model():
    # path model kamu
    model_path = r"D:\SKRIPSI\0PROJEK_TA\train\models\resnet50v2\best_resnet50v2_8020_fold4.h5"

    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model tidak ditemukan di: {model_path}")

    # ✅ Gunakan load_model, bukan load_weights
    model = tf.keras.models.load_model(model_path)
    print("✅ Model berhasil dimuat dari", model_path)
    model.summary()

    return model

if __name__ == '__main__':
    model = my_model()
