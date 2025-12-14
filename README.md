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
