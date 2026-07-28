import cv2
import os


# Gaussian Blur Method
def gaussian_denoise(filename):
    input_path = os.path.join("static/uploads", filename)
    output_path = os.path.join("static/uploads", "gaussian_" + filename)

    img = cv2.imread(input_path)

    # ⭐ Resize first → massive speed boost
    h, w, _ = img.shape
    max_size = 600
    if max(h, w) > max_size:
        scale = max_size / max(h, w)
        img = cv2.resize(img, (int(w * scale), int(h * scale)))

    # ⭐ Bilateral Filter (Smart Gaussian)
    denoised = cv2.bilateralFilter(
        img,
        d=9,
        sigmaColor=75,
        sigmaSpace=75
    )

    cv2.imwrite(output_path, denoised)
    return "gaussian_" + filename


# OpenCV FastNlMeans Method
def opencv_denoise(filename):
    input_path = os.path.join("static/uploads", filename)
    output_path = os.path.join("static/uploads", "opencv_" + filename)

    img = cv2.imread(input_path)

    # ⭐ Resize first → HUGE speed improvement
    h, w, _ = img.shape
    max_size = 600
    if max(h, w) > max_size:
        scale = max_size / max(h, w)
        img = cv2.resize(img, (int(w * scale), int(h * scale)))

    # ⭐ Optimized Non-Local Means
    denoised = cv2.fastNlMeansDenoisingColored(
        img,
        None,
        h=7,                # noise strength
        hColor=7,
        templateWindowSize=5,
        searchWindowSize=15  # ⚠️ this makes it FAST
    )

    cv2.imwrite(output_path, denoised)
    return "opencv_" + filename
