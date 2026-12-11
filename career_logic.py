"""Transparent Python scoring and recommendation logic for CareerPulse AI."""
from __future__ import annotations
from typing import Mapping


def readiness_score(skills: Mapping[str, int]) -> int:
    """Return a 0-100 score from skill levels rated 1-5."""
    if not skills:
        return 0
    values = [max(0, min(5, int(value))) for value in skills.values()]
    return round(sum(values) / (5 * len(values)) * 100)


def match_score(student: Mapping[str, int], required: Mapping[str, int]) -> int:
    """Return weighted skill coverage as an integer percentage."""
    if not required:
        return 0
    total = sum(max(1, int(level)) for level in required.values())
    earned = 0.0
    for skill, need in required.items():
        need = max(1, int(need))
        have = max(0, int(student.get(skill, 0)))
        earned += min(have / need, 1.0) * need
    return round(earned / total * 100)


def skill_gaps(student: Mapping[str, int], required: Mapping[str, int]) -> list[str]:
    """List skills where the student's self-rating is below the role requirement."""
    return [name for name, level in required.items() if int(student.get(name, 0)) < int(level)]


def recommend_next_steps(skills: Mapping[str, int]) -> list[str]:
    """Suggest the three lowest-rated skills, with friendly next steps."""
    if not skills:
        return ["Complete your skill assessment to receive a personalised plan."]
    weakest = sorted(skills.items(), key=lambda item: (int(item[1]), item[0]))[:3]
    return [f"Build {name}: practise with a small project and document what you learn." for name, _ in weakest]
