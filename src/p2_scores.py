import json

DATA_PATH = "data/scores.json"

def fetch_scores():
    with open(DATA_PATH) as f:
        return json.load(f)

def clean_score(raw):
    score = raw.get("score")
    if not isinstance(score, (int, float)):
        return None
    if score < 0 or score > 100:
        return None
    return raw