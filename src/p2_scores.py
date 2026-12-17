import json

DATA_PATH = "data/scores.json"

def fetch_scores():
    with open(DATA_PATH) as f:
        return json.load(f)
