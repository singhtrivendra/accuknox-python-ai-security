import json

import matplotlib.pyplot as plt

DATA_PATH = "data/scores.json"
CHART_PATH = "data/scores_chart.png"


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


def average_score(scores):
    return sum(scores) / len(scores)


def make_chart(records):
    names = [r["name"] for r in records]
    scores = [r["score"] for r in records]
    plt.bar(names, scores)
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.title("Student Test Scores")
    plt.savefig(CHART_PATH)


def main():
    raw_records = fetch_scores()

    valid = []
    for raw in raw_records:
        cleaned = clean_score(raw)
        if cleaned is not None:
            valid.append(cleaned)

    scores = [r["score"] for r in valid]
    print(f"Average score: {average_score(scores):.2f}")

    make_chart(valid)
    print(f"Chart saved to {CHART_PATH}")


if __name__ == "__main__":
    main()
