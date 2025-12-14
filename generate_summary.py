import json
import re

with open("audio.json", "r", encoding="utf-8") as f:
    segments = json.load(f)["segments"]

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def summarize(text):
    sentences = re.split(r'[.!?]', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 15]

    summary = sentences[0] if sentences else text
    key_points = sentences[:3]

    actions = [s for s in sentences if any(
        k in s.lower() for k in ["need to", "should", "action", "next step", "will"]
    )]

    return summary, key_points, actions

output = []

for i, seg in enumerate(segments, 1):
    text = clean_text(seg["text"])
    summary, key_points, actions = summarize(text)

    output.append({
        "scene": i,
        "start_time": seg["start"],
        "end_time": seg["end"],
        "summary": summary,
        "key_points": key_points,
        "action_items": actions
    })

with open("ai_scene_summaries.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2, ensure_ascii=False)

print("ai_scene_summaries.json generated")
