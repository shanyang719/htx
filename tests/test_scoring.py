from src.scoring import score


def test_similar_answer():

    expected = "14 days annual leave"

    actual = "Employees receive 14 days annual leave."

    assert score(expected, actual) >= 0.8