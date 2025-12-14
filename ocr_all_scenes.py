import pytesseract
from PIL import Image
import os
import json

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

scene_dir = "scenes"
results = []

for fname in sorted(os.listdir(scene_dir)):
    if fname.lower().endswith(".jpg"):
        path = os.path.join(scene_dir, fname)
        img = Image.open(path)
        text = pytesseract.image_to_string(img, config="--oem 3 --psm 6")

        results.append({
            "image": fname,
            "ocr_text": text.strip()
        })

with open("scene_ocr.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print("scene_ocr.json created successfully")

