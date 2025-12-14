import subprocess
import sys
import os

VIDEO = sys.argv[1]

def run(cmd):
    print(f"\n▶ Running: {cmd}")
    subprocess.run(cmd, shell=True, check=True)

# 1. Extract audio
run(f'ffmpeg -y -i "{VIDEO}" -ac 1 -ar 16000 audio.wav')

# 2. Transcribe audio
run('whisper audio.wav --model small --output_format json')

# 3. Generate captions
run('python make_srt.py')

# 4. Burn captions
run(f'ffmpeg -y -i "{VIDEO}" -vf "subtitles=captions.srt" captioned_video.mp4')

# 5. Scene detection
run(f'scenedetect -i "{VIDEO}" detect-content save-images -o scenes/')

# 6. OCR all scenes
run('python ocr_all_scenes.py')

# 7. Generate report
run('python generate_report.py')

# 8. Convert report to PDF
run('& "C:\\Program Files\\LibreOffice\\program\\soffice.exe" --headless --convert-to pdf meeting_report.docx')

print("\n✅ SINGLE-CLICK PIPELINE COMPLETED SUCCESSFULLY")
