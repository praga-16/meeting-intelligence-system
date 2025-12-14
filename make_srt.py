import json

def format_time(seconds):
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = seconds % 60
    return f"{h:02}:{m:02}:{s:06.3f}".replace('.', ',')

with open("audio.json", "r", encoding="utf-8") as f:
    data = json.load(f)

with open("captions.srt", "w", encoding="utf-8") as srt:
    i = 1
    for seg in data["segments"]:
        srt.write(f"{i}\n")
        srt.write(f"{format_time(seg['start'])} --> {format_time(seg['end'])}\n")
        srt.write(seg["text"].strip() + "\n\n")
        i += 1

print("captions.srt created")
