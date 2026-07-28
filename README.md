# AI Image Denoising Web App

A Flask-based web application that removes noise from images using traditional image-processing techniques and AI-powered enhancement.

The application allows users to upload an image, select a denoising method, compare the original and processed results, and download the enhanced image.

---

## Features

- Upload images through a web interface
- Gaussian denoising
- OpenCV Non-Local Means denoising
- AI-powered enhancement using Real-ESRGAN
- Compare original and processed images
- Download processed images
- Modern glassmorphism user interface

---

## Technologies Used

- Python
- Flask
- OpenCV
- PyTorch
- Real-ESRGAN
- NumPy
- HTML
- CSS
- JavaScript

---

## Project Structure

```text
AI-DENOISE-WEB/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── models/
│   ├── realesrgan_inference.py
│   └── realesrgan/
│
├── static/
│   ├── bckg.jpg
│   └── uploads/
│
├── templates/
│   └── index.html
│
├── test_images/
│
└── utils/
    └── traditional.py
```

---

## Denoising Methods

### Gaussian

Uses Gaussian filtering for traditional image denoising.

### OpenCV

Uses OpenCV's Non-Local Means algorithm to remove image noise while preserving details.

### AI Super Denoise

Uses the pretrained **Real-ESRGAN** model to enhance image quality and restore fine details.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Avy-fr/AI-DENOISE-WEB.git
cd AI-DENOISE-WEB
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it (Windows):

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Model Setup

This project uses the pretrained **RealESRGAN_x4plus** model.

The model is **not included** in this repository because it is a large file.

Download it from the official Real-ESRGAN releases:

https://github.com/xinntao/Real-ESRGAN/releases

After downloading **RealESRGAN_x4plus.pth**, place it here:

```text
models/realesrgan/RealESRGAN_x4plus.pth
```

---

## Run the Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## Sample Images

Sample images are included in:

```text
test_images/
```

Generated output images are saved in:

```text
static/uploads/
```

---

## Future Improvements

- Batch image processing
- Adjustable denoising strength
- Additional AI models
- Better image comparison slider
- Cloud deployment

---

## Author

**Aman**