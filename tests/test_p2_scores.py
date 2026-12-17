from src.p2_scores import clean_score, average_score


def test_valid_score_stays_valid():
    row = {"name": "Asha", "score": 82}
    assert clean_score(row) == row


def test_text_score_is_rejected():
    assert clean_score({"name": "Bad Row", "score": "abc"}) is None


def test_too_high_score_is_rejected():
    assert clean_score({"name": "Too High", "score": 105}) is None


def test_missing_score_is_rejected():
    assert clean_score({"name": "No Score"}) is None
    

def test_average_of_known_scores():
    assert average_score([80, 90, 100]) == 90