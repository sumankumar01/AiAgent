import json
from pathlib import Path

DATA_FILE = Path("data/feedback.json")

def save_feedback(data):

    DATA_FILE.parent.mkdir(exist_ok=True)

    existing = []

    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                existing = json.load(f)
        except:
            existing = []

    existing.append(data)

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(existing, f, indent=2)