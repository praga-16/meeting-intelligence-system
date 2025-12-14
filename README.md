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
