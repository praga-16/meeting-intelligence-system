import json
import os
from docx import Document
from docx.shared import Inches

# Load transcript
with open("audio.json", "r", encoding="utf-8") as f:
    transcript = json.load(f)["segments"]

# Load OCR
ocr_map = {}
with open("scene_ocr.json", "r", encoding="utf-8") as f:
    for item in json.load(f):
        ocr_map[item["image"]] = item["ocr_text"]

doc = Document()
doc.add_heading("Meeting Video Captioning & Documentation Report", level=1)

scene_files = sorted(os.listdir("scenes"))

for idx, img_name in enumerate(scene_files, 1):
    doc.add_heading(f"Scene {idx}", level=2)

    img_path = os.path.join("scenes", img_name)
    doc.add_picture(img_path, width=Inches(5))

    if idx - 1 < len(transcript):
        seg = transcript[idx - 1]
        doc.add_paragraph(
            f"Timestamp: {seg['start']:.2f}s – {seg['end']:.2f}s\n"
            f"Spoken Content:\n{seg['text']}"
        )

    ocr_text = ocr_map.get(img_name, "")
    if ocr_text:
        doc.add_paragraph("On-Screen Text (OCR):")
        doc.add_paragraph(ocr_text)

doc.save("meeting_report.docx")
print("meeting_report.docx generated")

