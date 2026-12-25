import json
import os

js_path = r"C:\Users\ADMIN\.gemini\antigravity-ide\scratch\trac-nghiem-quan-tri-mang\questions.js"
json_path = r"C:\Users\ADMIN\.gemini\antigravity-ide\scratch\trac-nghiem-quan-tri-mang\quiz_data.json"

content = open(js_path, "r", encoding="utf-8").read()
prefix = "const QUIZ_DATABASE = "
idx = content.find(prefix)
if idx != -1:
    raw_json = content[idx + len(prefix):].strip()
    if raw_json.endswith(";"):
        raw_json = raw_json[:-1].strip()
    data = json.loads(raw_json)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Exported {len(data)} questions to quiz_data.json")
