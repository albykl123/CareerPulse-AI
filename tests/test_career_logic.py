from career_logic import readiness_score, match_score, skill_gaps


def test_readiness_score():
    assert readiness_score({"Python": 5, "SQL": 3}) == 80


def test_empty_readiness():
    assert readiness_score({}) == 0


def test_match_score():
    assert match_score({"Python": 4, "SQL": 2}, {"Python": 4, "SQL": 4}) == 75


def test_skill_gaps():
    assert skill_gaps({"Python": 4, "SQL": 2}, {"Python": 3, "SQL": 4}) == ["SQL"]
