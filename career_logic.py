"""Transparent Python scoring and recommendation logic for CareerPulse AI."""
from __future__ import annotations
from typing import Mapping, Sequence

ROLE_PATHWAYS: dict[str, dict[str, int]] = {
    "Python Developer": {"Python": 4, "SQL": 3, "Problem Solving": 4, "Communication": 2},
    "Data Analyst": {"Excel": 4, "SQL": 4, "Power BI": 3, "Communication": 3, "Problem Solving": 3},
    "Frontend Developer": {"Web Development": 4, "Java": 3, "Problem Solving": 3, "Communication": 2},
    "Business Analyst": {"Excel": 4, "Communication": 4, "Problem Solving": 4, "SQL": 2, "Power BI": 2},
    "Operations Associate": {"Excel": 3, "Communication": 4, "Problem Solving": 3, "Power BI": 2},
    "HR Operations Associate": {"Communication": 4, "Excel": 3, "Problem Solving": 3, "Power BI": 2},
    "Digital Marketing Associate": {"Communication": 4, "Excel": 3, "Problem Solving": 3, "Web Development": 2},
}

PROJECT_IDEAS: dict[str, list[str]] = {
    "Python Developer": [
        "Build a Python automation tool that solves a clearly defined repetitive task.",
        "Create a small REST API with input validation, error handling and unit tests.",
    ],
    "Data Analyst": [
        "Analyse a public dataset with SQL and explain five evidence-backed findings.",
        "Build an interactive Power BI dashboard with documented KPIs and filters.",
    ],
    "Frontend Developer": [
        "Build a responsive portfolio with accessible navigation and a contact form.",
        "Create a task-management interface with search, filters and local persistence.",
    ],
    "Business Analyst": [
        "Write a short requirements document and user stories for a real-world workflow.",
        "Create a KPI dashboard and explain the decisions each metric supports.",
    ],
    "Operations Associate": [
        "Build an operations tracker with status validation and weekly summary reports.",
        "Document a process improvement case study with before-and-after measures.",
    ],
    "HR Operations Associate": [
        "Create a candidate pipeline tracker with stages, follow-ups and summary metrics.",
        "Prepare a structured onboarding checklist and employee feedback analysis.",
    ],
    "Digital Marketing Associate": [
        "Create a campaign performance case study with reach, engagement and conversion metrics.",
        "Build a simple content calendar and analyse the performance of sample posts.",
    ],
}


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


def build_career_blueprint(
    profile: Mapping[str, str],
    skills: Mapping[str, int],
    target_roles: Sequence[str],
    projects: Sequence[str] = (),
    experience: str = "",
    certifications: Sequence[str] = (),
    weekly_hours: int = 6,
    horizon: str = "Next 90 days",
) -> dict:
    """Create a transparent, personalised career plan from student-entered data."""
    selected_roles = [role for role in target_roles if role in ROLE_PATHWAYS]
    if not selected_roles:
        selected_roles = list(ROLE_PATHWAYS)

    role_results = []
    for role in selected_roles:
        required = ROLE_PATHWAYS[role]
        role_results.append({
            "role": role,
            "match": match_score(skills, required),
            "gaps": skill_gaps(skills, required),
            "requirements": required,
        })
    role_results.sort(key=lambda item: (-item["match"], item["role"]))
    top_role = role_results[0]

    strengths = [name for name, value in sorted(skills.items(), key=lambda item: (-int(item[1]), item[0])) if int(value) >= 4]
    gaps = top_role["gaps"]
    name = (profile.get("name") or "Student").strip() or "Student"
    course = profile.get("course", "Student")
    interest = profile.get("interest", top_role["role"])
    location = profile.get("location", "Not specified")
    graduation = profile.get("graduation", "Not specified")
    strongest_text = ", ".join(strengths[:4]) if strengths else "a developing mix of technical and professional skills"
    extra_strengths = (profile.get("other_strengths") or "").strip()
    if extra_strengths:
        strongest_text = f"{strongest_text}; additional strengths: {extra_strengths}"
    project_text = ", ".join(projects) if projects else "coursework and practical projects that demonstrate applied skills"
    headline = f"Entry-Level {top_role['role']} Candidate | {course} | {strongest_text}"
    summary = (
        f"{name} is a {course} learner / graduate interested in {interest}. Their current self-assessed strengths include "
        f"{strongest_text}. They are targeting opportunities in {location} and are building practical evidence through "
        f"{project_text}. The next development priorities are {', '.join(gaps[:3]) if gaps else 'deeper project work and interview practice'}."
    )

    ideas = PROJECT_IDEAS.get(top_role["role"], PROJECT_IDEAS["Python Developer"])
    focus = gaps[:3] if gaps else ["Portfolio depth", "Interview communication"]
    hours = max(1, int(weekly_hours))
    weekly_plan = []
    for index, skill in enumerate(focus, start=1):
        weekly_plan.append({
            "week": f"Week {index}",
            "focus": f"Strengthen {skill}",
            "action": f"Complete one guided exercise in {skill}, then apply it in a small portfolio task.",
            "time": f"{hours} hours this week",
        })
    weekly_plan.append({
        "week": f"Week {len(weekly_plan) + 1}",
        "focus": "Portfolio and job applications",
        "action": "Polish one project README, update your resume with verified evidence and apply to suitable entry-level roles.",
        "time": f"{hours} hours this week",
    })

    actions = [
        "Prepare a one-page resume using only skills, projects and achievements you can explain.",
        "Publish at least one complete project with a README, screenshots and setup instructions.",
        "Practise a 60-second introduction and two project explanations.",
        "Review role requirements before applying and tailor the resume to each role.",
    ]
    if not projects:
        actions.insert(0, "Add at least one practical project; do not list projects you have not completed.")

    return {
        "profile": {
            "name": name,
            "course": course,
            "graduation": graduation,
            "interest": interest,
            "location": location,
            "experience": experience.strip(),
            "certifications": list(certifications),
            "projects": list(projects),
            "weekly_hours": hours,
            "horizon": horizon,
        },
        "readiness": readiness_score(skills),
        "skills": {key: int(value) for key, value in skills.items()},
        "other_strengths": extra_strengths,
        "sample_opportunities": [],
        "strengths": strengths,
        "top_role": top_role,
        "role_matches": role_results,
        "resume_headline": headline,
        "professional_summary": summary,
        "project_ideas": ideas,
        "weekly_plan": weekly_plan,
        "actions": actions,
    }


def blueprint_to_markdown(report: Mapping) -> str:
    """Format a generated blueprint as a portable Markdown report."""
    profile = report["profile"]
    role = report["top_role"]
    lines = [
        "# CareerPulse AI — Personal Career Blueprint",
        "",
        f"**Student:** {profile['name']}  ",
        f"**Programme:** {profile['course']}  ",
        f"**Graduation status:** {profile['graduation']}  ",
        f"**Career interest:** {profile['interest']}  ",
        f"**Preferred location:** {profile['location']}  ",
        f"**Planning horizon:** {profile['horizon']}  ",
        f"**Weekly learning time:** {profile['weekly_hours']} hours",
        "",
        "## Career readiness",
        f"Self-assessment score: **{report['readiness']} / 100**",
        "This is an indicative self-assessment, not a hiring prediction.",
        "",
        "## Best-fit target role",
        f"**{role['role']} — {role['match']}% skills match**",
        f"Skills to strengthen: {', '.join(role['gaps']) if role['gaps'] else 'No gaps in the selected role checklist'}",
        "",
        "## Role comparison",
        *[f"- {item['role']}: {item['match']}% match; focus areas: {', '.join(item['gaps']) if item['gaps'] else 'continue building evidence'}" for item in report['role_matches']],
        "",
        "## Skill self-assessment",
        *[f"- {skill}: {level}/5" for skill, level in report["skills"].items()],
        "",
        "Additional strengths: " + (report.get("other_strengths") or "Not provided"),
        "",
        "## Sample opportunity matches",
        *[f"- {item['role']} at {item['company']} ({item['location']}): {item['match']}% skills match; gaps: {item['gaps'] or 'None listed'}." for item in report.get("sample_opportunities", [])],
        "",
        "## Resume headline",
        report["resume_headline"],
        "",
        "## Professional summary draft",
        report["professional_summary"],
        "",
        "## Project ideas",
        *[f"- {idea}" for idea in report["project_ideas"]],
        "",
        "## Weekly action plan",
        *[f"- **{item['week']} — {item['focus']}:** {item['action']} ({item['time']})." for item in report["weekly_plan"]],
        "",
        "## Application checklist",
        *[f"- [ ] {action}" for action in report["actions"]],
        "",
        "## Student-provided experience and credentials",
        f"Experience: {profile['experience'] or 'Not provided'}",
        f"Projects: {', '.join(profile['projects']) if profile['projects'] else 'Not provided'}",
        f"Certifications: {', '.join(profile['certifications']) if profile['certifications'] else 'Not provided'}",
        "",
        "---",
        "Generated by CareerPulse AI using transparent rule-based scoring and student-entered information. Validate all details before using them in an application.",
    ]
    return "\n".join(lines)
