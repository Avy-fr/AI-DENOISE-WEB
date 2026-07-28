from flask import Flask, render_template, request
import os
from utils.traditional import gaussian_denoise, opencv_denoise
from models.realesrgan_inference import enhance_image


app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Upload + Process
@app.route("/upload", methods=["POST"])
def upload():
    method = request.form.get("method")

    # Upload or reuse image
    if "file" in request.files and request.files["file"].filename != "":
        file = request.files["file"]
        filename = file.filename
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)
    else:
        filename = request.form.get("filename")

    input_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    # Apply methods
    if method == "gaussian":
        denoised_file = gaussian_denoise(filename)

    elif method == "opencv":
        denoised_file = opencv_denoise(filename)

    elif method == "deep":
        temp_file = opencv_denoise(filename)
        temp_path = os.path.join(app.config["UPLOAD_FOLDER"], temp_file)

        output_filename = "ai_" + filename
        output_path = os.path.join(app.config["UPLOAD_FOLDER"], output_filename)

        enhance_image(temp_path, output_path)

        denoised_file = output_filename

    else:
        denoised_file = filename  # fallback

    return render_template(
        "index.html",
        filename=filename,
        denoised=denoised_file,
        method=method
    )


if __name__ == "__main__":
    app.run(debug=True)