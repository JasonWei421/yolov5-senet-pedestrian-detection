import time
from pathlib import Path

from flask import Flask, jsonify, render_template, request, url_for
from PIL import Image
from werkzeug.utils import secure_filename

from yolo import YOLO


BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "static" / "uploads"
RESULT_DIR = BASE_DIR / "static" / "results"
ALLOWED_EXTENSIONS = {".bmp", ".gif", ".jpeg", ".jpg", ".png", ".tif", ".tiff"}

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
RESULT_DIR.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
yolo = YOLO()


def allowed_file(filename):
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/process_image", methods=["POST"])
def process_image():
    if "file" not in request.files:
        return jsonify({"ok": False, "message": "No file uploaded."}), 400

    file = request.files["file"]
    if not file.filename:
        return jsonify({"ok": False, "message": "Please choose an image first."}), 400

    if not allowed_file(file.filename):
        return jsonify({"ok": False, "message": "Unsupported image format."}), 400

    suffix = Path(file.filename).suffix.lower()
    stem = Path(secure_filename(file.filename)).stem or "image"
    timestamp = int(time.time() * 1000)
    upload_name = f"{stem}_{timestamp}{suffix}"
    result_name = f"{stem}_{timestamp}_result.jpg"
    upload_path = UPLOAD_DIR / upload_name
    result_path = RESULT_DIR / result_name

    file.save(upload_path)

    with Image.open(upload_path) as image:
        image = image.convert("RGB")
        result = yolo.detect_image(image, crop=False, count=False)
        result.save(result_path, quality=95)

    return jsonify(
        {
            "ok": True,
            "message": "Detection complete.",
            "original_url": url_for("static", filename=f"uploads/{upload_name}"),
            "result_url": url_for("static", filename=f"results/{result_name}"),
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
