import json

content = open(r"C:\Users\ADMIN\.gemini\antigravity-ide\scratch\trac-nghiem-quan-tri-mang\questions.js", "r", encoding="utf-8").read()
prefix = "const QUIZ_DATABASE = "
idx = content.find(prefix)
if idx != -1:
    raw_json = content[idx + len(prefix):].strip()
    if raw_json.endswith(";"):
        raw_json = raw_json[:-1].strip()
    data = json.loads(raw_json)
    print("Total questions in questions.js:", len(data))
    for q in data:
        if "image" in q:
            print(f"Question {q['id']} has image: {q['image']}")
