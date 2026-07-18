<div align="center">

# 👁️ Cataract Detection Web Application

Deep Learning-based Cataract Detection using **TensorFlow**, **Flask**, and **Computer Vision**

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange?logo=tensorflow)
![Flask](https://img.shields.io/badge/Flask-Web_App-black?logo=flask)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green?logo=opencv)
![License](https://img.shields.io/badge/License-Academic-blue)

</div>

---

# 📖 Overview

This project is a web-based cataract detection application developed as my undergraduate final project.

The application utilizes a Deep Learning image classification model to detect whether an eye image belongs to a **Normal** eye or a **Cataract** eye.

Users can upload an eye image through a web interface, and the application will classify the image using a trained Convolutional Neural Network (CNN).

---

# ✨ Features

- Upload eye image
- Cataract detection using Deep Learning
- Normal / Cataract classification
- Image preprocessing
- Fast prediction using TensorFlow
- Responsive web interface
- Training notebooks included
- Evaluation results included

---

# 🛠 Tech Stack

| Technology | Description |
|------------|-------------|
| Python | Programming Language |
| Flask | Backend Framework |
| TensorFlow / Keras | Deep Learning |
| OpenCV | Image Processing |
| NumPy | Numerical Computing |
| Pillow | Image Handling |
| HTML | Frontend |
| CSS | Styling |
| JavaScript | User Interaction |

---

# 🧠 Deep Learning Model

The model was trained using three CNN architectures:

- MobileNetV2
- ResNet50
- ResNet50V2 ✅ (Best Model)

Dataset Split:

- 80% Training
- 20% Testing

Training includes:

- Accuracy
- Loss
- Confusion Matrix
- Classification Report
- Early Stopping
- Model Checkpoint

---

# 📂 Project Structure

```text
PROJEK-TA-NURI
│
├── app
│   ├── static
│   ├── templates
│   ├── app.py
│   └── model.py
│
├── screenshots
│
├── train
│   ├── notebooks
│   └── results
│
├── README.md
└── requirements.txt
```

---

# 📸 Application Screenshots

## Landing Page

![](screenshots/landing-page.png)

---

## Information Page

![](screenshots/info-page.png)

---

## Developer Page

![](screenshots/developer-page.png)

---

## Cataract Detection Result

![](screenshots/detection-page-cataract.png)

---

## Normal Detection Result

![](screenshots/detection-page-normal.png)

---

# 📊 Training Results

The project also includes:

- Accuracy Plot
- Loss Plot
- Confusion Matrix
- Evaluation Results
- Training History
- Saved Best Model (.h5)

These files can be found in:

```text
train/results/
```

---

# 🚀 Installation

Clone this repository

```bash
git clone https://github.com/nurryy/cataract-detection-webapp.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app/app.py
```

Open browser

```
http://localhost:5000
```

---

# 📦 Requirements

```
Flask
TensorFlow
OpenCV
NumPy
Pillow
Scikit-learn
Pandas
Matplotlib
Seaborn
```

---

# 👩‍💻 Author

**Nuri Iman Sari**

Undergraduate Student

Department of Informatics

Halu Oleo University

GitHub:
https://github.com/nurryy

---

# ⭐ Acknowledgements

This project was developed as part of my undergraduate thesis focusing on applying Deep Learning techniques for cataract detection from eye images.
