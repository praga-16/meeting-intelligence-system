# Meeting Video Captioning & Documentation System

## 📌 Overview
This project is a Python-based automated system that processes meeting videos and generates:
- Captioned videos with burned-in subtitles
- Detailed, timestamped documentation reports (DOCX & PDF)

The system ensures that no critical information is missed by capturing spoken content, screen changes, on-screen text, and AI-generated summaries.

---

## 🎯 Features
- 🎥 Supports local video files (MP4, MOV, AVI)
- 🔊 Speech-to-text transcription using Whisper
- 📝 Automatic caption generation (SRT)
- 🎬 Burned-in captions on video
- 🖼 Scene/screen change detection
- 🔤 OCR for on-screen text extraction
- 📄 Automated DOCX & PDF report generation
- 🧠 AI-style summaries & key points
- ⚡ Single-click automated execution

---

## 🛠 Tech Stack
- Python
- FFmpeg
- Whisper (Speech-to-Text)
- PySceneDetect
- Tesseract OCR
- python-docx
- LibreOffice (PDF conversion)

---

## 🚀 Single-Click Execution

```bash
python run_pipeline.py <video_file_or_url>
```
## code
```python
import subprocess
import sys

VIDEO = sys.argv[1]

def run(cmd):
    print(f"\n▶ Running: {cmd}")
    subprocess.run(cmd, shell=True, check=True)

# 1. Extract audio
run(f'ffmpeg -y -i "{VIDEO}" -ac 1 -ar 16000 audio.wav')

# 2. Transcribe
run('whisper audio.wav --model small --output_format json')

# 3. Captions
run('python make_srt.py')

# 4. Burn captions
run(f'ffmpeg -y -i "{VIDEO}" -vf "subtitles=captions.srt" captioned_video.mp4')

# 5. Scene detection
run(f'scenedetect -i "{VIDEO}" detect-content save-images -o scenes/')

# 6. OCR
run('python ocr_all_scenes.py')

# 7. AI summaries ✅ (NEW)
run('python generate_ai_summaries.py')

# 8. Report generation (with AI summaries)
run('python generate_report.py')

# 9. PDF conversion
run('& "C:\\Program Files\\LibreOffice\\program\\soffice.exe" --headless --convert-to pdf meeting_report.docx')

print("\n✅ SINGLE-CLICK PIPELINE COMPLETED (WITH AI SUMMARIES)")
```
## modules:
```python
import os
import json
import time
import re
import pytesseract
from PIL import Image
from docx import Document
from docx.shared import Inches

# -----------------------------
# CONFIG
# -----------------------------
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
SCENE_DIR = "scenes"
AUDIO_JSON = "audio.json"

# -----------------------------
# 1. CAPTION GENERATION (SRT)
# -----------------------------
def format_time(seconds):
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = seconds % 60
    return f"{h:02}:{m:02}:{s:06.3f}".replace(".", ",")

def generate_srt():
    with open(AUDIO_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    with open("captions.srt", "w", encoding="utf-8") as srt:
        for i, seg in enumerate(data["segments"], 1):
            srt.write(f"{i}\n")
            srt.write(f"{format_time(seg['start'])} --> {format_time(seg['end'])}\n")
            srt.write(seg["text"].strip() + "\n\n")

    print("✔ captions.srt created")

# -----------------------------
# 2. OCR MODULE
# -----------------------------
def run_ocr():
    results = []

    for img in sorted(os.listdir(SCENE_DIR)):
        if img.lower().endswith(".jpg"):
            path = os.path.join(SCENE_DIR, img)
            text = pytesseract.image_to_string(
                Image.open(path),
                config="--oem 3 --psm 6"
            )
            results.append({
                "image": img,
                "ocr_text": text.strip()
            })

    with open("scene_ocr.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("✔ scene_ocr.json generated")

# -----------------------------
# 3. AI-STYLE SUMMARY MODULE
# -----------------------------
def generate_ai_summaries():
    with open(AUDIO_JSON, "r", encoding="utf-8") as f:
        segments = json.load(f)["segments"]

    def summarize(text):
        sentences = re.split(r"[.!?]", text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 15]

        summary = sentences[0] if sentences else text
        key_points = sentences[:3]
        actions = [
            s for s in sentences
            if any(k in s.lower() for k in ["need to", "should", "will", "action"])
        ]

        return summary, key_points, actions

    output = []

    for i, seg in enumerate(segments, 1):
        summary, kp, actions = summarize(seg["text"])
        output.append({
            "scene": i,
            "summary": summary,
            "key_points": kp,
            "action_items": actions
        })

    with open("ai_scene_summaries.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print("✔ ai_scene_summaries.json generated")

# -----------------------------
# 4. REPORT GENERATION (DOCX)
# -----------------------------
def generate_report():
    with open(AUDIO_JSON, "r", encoding="utf-8") as f:
        transcript = json.load(f)["segments"]

    ocr_map = {}
    if os.path.exists("scene_ocr.json"):
        with open("scene_ocr.json", "r", encoding="utf-8") as f:
            for i in json.load(f):
                ocr_map[i["image"]] = i["ocr_text"]

    ai_map = {}
    if os.path.exists("ai_scene_summaries.json"):
        with open("ai_scene_summaries.json", "r", encoding="utf-8") as f:
            for i in json.load(f):
                ai_map[i["scene"]] = i

    doc = Document()
    doc.add_heading("Meeting Intelligence Report", level=1)

    scene_files = sorted(os.listdir(SCENE_DIR))

    for idx, img in enumerate(scene_files, 1):
        doc.add_heading(f"Scene {idx}", level=2)
        doc.add_picture(os.path.join(SCENE_DIR, img), width=Inches(5))

        if idx - 1 < len(transcript):
            seg = transcript[idx - 1]
            doc.add_paragraph(
                f"Timestamp: {seg['start']:.2f}s – {seg['end']:.2f}s\n"
                f"Speech:\n{seg['text']}"
            )

        if img in ocr_map and ocr_map[img]:
            doc.add_paragraph("On-Screen Text (OCR):")
            doc.add_paragraph(ocr_map[img])

        if idx in ai_map:
            doc.add_paragraph("AI Summary:")
            doc.add_paragraph(ai_map[idx]["summary"])

            for kp in ai_map[idx]["key_points"]:
                doc.add_paragraph(f"- {kp}", style="List Bullet")

            if ai_map[idx]["action_items"]:
                doc.add_paragraph("Action Items:")
                for act in ai_map[idx]["action_items"]:
                    doc.add_paragraph(f"- {act}", style="List Bullet")

    filename = f"meeting_report_{int(time.time())}.docx"
    doc.save(filename)

    print(f"✔ {filename} generated")

# -----------------------------
# MAIN EXECUTION
# -----------------------------
if __name__ == "__main__":
    generate_srt()
    run_ocr()
    generate_ai_summaries()
    generate_report()
    print("\n✅ ALL MODULES EXECUTED SUCCESSFULLY")
```


