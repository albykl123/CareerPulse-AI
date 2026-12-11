from career_logic import (
    readiness_score,
    match_score,
    skill_gaps,
    build_career_blueprint,
    blueprint_to_markdown,
)


def test_readiness_score():
    assert readiness_score({"Python": 5, "SQL": 3}) == 80


def test_empty_readiness():
    assert readiness_score({}) == 0


def test_match_score():
    assert match_score({"Python": 4, "SQL": 2}, {"Python": 4, "SQL": 4}) == 75


def test_skill_gaps():
    assert skill_gaps({"Python": 4, "SQL": 2}, {"Python": 3, "SQL": 4}) == ["SQL"]


def test_blueprint_selects_best_role_and_exports():
    report = build_career_blueprint(
        profile={"name": "Asha", "course": "MCA", "interest": "Python Developer", "location": "Noida"},
        skills={"Python": 5, "SQL": 4, "Excel": 2, "Communication": 3, "Problem Solving": 4, "Power BI": 2, "Java": 2, "Web Development": 2},
        target_roles=["Python Developer", "Data Analyst"],
        projects=["Career dashboard"],
    )
    assert report["top_role"]["role"] == "Python Developer"
    assert report["readiness"] > 0
    assert "Career Blueprint" in blueprint_to_markdown(report)
    assert report["weekly_plan"]
