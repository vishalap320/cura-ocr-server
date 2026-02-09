from flask import Flask, request, jsonify
import pytesseract
from PIL import Image
from pdf2image import convert_from_bytes

app = Flask(__name__)

# Tell Python where Tesseract is installed
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


@app.route("/ocr", methods=["POST"])
def ocr():

    file = request.files["file"]

    filename = file.filename.lower()

    text = ""

    # For Images
    if filename.endswith((".jpg", ".png", ".jpeg")):

        img = Image.open(file)
        text = pytesseract.image_to_string(img)

    # For PDF
    elif filename.endswith(".pdf"):

        pages = convert_from_bytes(file.read())

        for page in pages:
            text += pytesseract.image_to_string(page)

    else:
        return jsonify({"error": "Unsupported file type"})


    return jsonify({"text": text})


if __name__ == "__main__":

    import os

    port = int(os.environ.get("PORT", 5000))

    app.run(host="0.0.0.0", port=port)

