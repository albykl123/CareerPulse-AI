"""Interactive Career Blueprint Builder page."""
import json
import pandas as pd
import streamlit as st

from career_logic import ROLE_PATHWAYS, build_career_blueprint, blueprint_to_markdown, match_score, skill_gaps
from ui_shared import SKILLS, SAMPLE_JOBS, page_heading

ROLE_OPTIONS = list(ROLE_PATHWAYS)
LOCATION_OPTIONS = ["Noida", "Delhi NCR", "Gurugram", "Remote", "Other"]


def render_builder():
    page_heading(
        "BUILD / PERSONAL CAREER PLAN",
        "Career Blueprint Builder",
        "Enter your details once and generate a structured career report, role matches, resume draft and weekly action plan.",
    )
    st.info("The builder uses transparent Python scoring and the information you enter. Role examples and opportunity data are illustrative; this is not a live vacancy feed or an AI hiring prediction.")

    default_skills = st.session_state.get("skills", {skill: 2 for skill in SKILLS})
    with st.form("career_blueprint_form"):
        st.markdown("### 1 · Student details")
        c1, c2 = st.columns(2)
        name = c1.text_input("Full name", value=st.session_state.get("student_name", ""))
        course_options = ["MCA", "BCA", "BBA", "MBA", "B.Sc.", "B.Com", "Other"]
        current_course = st.session_state.get("course", "MCA")
        course = c2.selectbox("Programme", course_options, index=course_options.index(current_course) if current_course in course_options else 0)
        c3, c4 = st.columns(2)
        graduation = c3.selectbox("Current status", ["Currently studying", "Final semester", "Graduated"])
        graduation_year = c4.number_input("Expected / completed graduation year", min_value=2020, max_value=2035, value=2027, step=1)

        st.markdown("### 2 · Career direction")
        c5, c6 = st.columns(2)
        target_roles = c5.multiselect("Roles you want to explore", ROLE_OPTIONS, default=["Python Developer", "Data Analyst"])
        interest = c6.selectbox("Primary career interest", ROLE_OPTIONS + ["Still exploring"])
        preferred_locations = st.multiselect("Preferred work locations", LOCATION_OPTIONS, default=["Delhi NCR", "Noida"])
        horizon = st.selectbox("Your planning horizon", ["Next 30 days", "Next 60 days", "Next 90 days", "Next 6 months"], index=2)
        weekly_hours = st.slider("Time you can invest in career preparation each week", 1, 30, 6)

        st.markdown("### 3 · Skill self-assessment")
        st.caption("Rate your current level honestly: 1 Beginner · 2 Basic · 3 Intermediate · 4 Advanced · 5 Highly proficient.")
        skill_cols = st.columns(2)
        entered_skills = {}
        for index, skill in enumerate(SKILLS):
            with skill_cols[index % 2]:
                entered_skills[skill] = st.slider(skill, 1, 5, int(default_skills.get(skill, 2)), key=f"builder_skill_{skill}")

        st.markdown("### 4 · Evidence of your work")
        projects_text = st.text_area("Projects (one project per line)", placeholder="Example: CareerPulse AI — Python and Streamlit career readiness app\nExample: Student performance dashboard — Power BI")
        experience = st.text_area("Internship / work experience", placeholder="Role, organisation, duration and what you actually worked on.")
        certifications_text = st.text_area("Certifications / courses (one per line)", placeholder="Python for Everybody\nPower BI fundamentals")
        strengths_text = st.text_input("Other strengths (optional)", placeholder="Teamwork, research, leadership, problem solving")
        generate = st.form_submit_button("Generate my career blueprint", type="primary", use_container_width=True)

    if generate:
        if not name.strip():
            st.error("Please enter your name to generate the report.")
        elif not target_roles:
            st.error("Choose at least one role so the matching engine can compare your skills with a target.")
        else:
            projects = [line.strip() for line in projects_text.splitlines() if line.strip()]
            certifications = [line.strip() for line in certifications_text.splitlines() if line.strip()]
            location = ", ".join(preferred_locations) if preferred_locations else "Open to suitable locations"
            profile = {
                "name": name.strip(),
                "course": course,
                "graduation": f"{graduation} · {int(graduation_year)}",
                "interest": interest if interest != "Still exploring" else ", ".join(target_roles),
                "location": location,
                "other_strengths": strengths_text.strip(),
            }
            report = build_career_blueprint(
                profile=profile,
                skills=entered_skills,
                target_roles=target_roles,
                projects=projects,
                experience=experience,
                certifications=certifications,
                weekly_hours=weekly_hours,
                horizon=horizon,
            )
            sample_matches = []
            for _, job in SAMPLE_JOBS.iterrows():
                sample_matches.append({
                    "role": job["Role"],
                    "company": job["Company"],
                    "location": job["Location"],
                    "match": match_score(entered_skills, job["Skills"]),
                    "gaps": ", ".join(skill_gaps(entered_skills, job["Skills"])) or "None",
                })
            report["sample_opportunities"] = sorted(sample_matches, key=lambda item: item["match"], reverse=True)[:4]
            st.session_state.career_blueprint = report
            st.session_state.skills = entered_skills
            st.session_state.student_name = name.strip()
            st.session_state.course = course
            st.session_state.specialisation = profile["interest"]
            st.session_state.location = location
            st.session_state.graduation = graduation
            st.success("Your career blueprint has been generated.")

    report = st.session_state.get("career_blueprint")
    if not report:
        st.markdown("### What your report will include")
        c1, c2, c3 = st.columns(3)
        c1.markdown("**Career fit**\n\nReadiness score, target-role comparison and skill gaps.")
        c2.markdown("**Career materials**\n\nResume headline, professional summary and portfolio project ideas.")
        c3.markdown("**Action plan**\n\nA weekly learning plan and an application checklist.")
        return

    st.divider()
    st.markdown("## Your generated career blueprint")
    profile = report["profile"]
    best = report["top_role"]
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Career readiness", f"{report['readiness']} / 100")
    m2.metric("Best-fit role", best["role"])
    m3.metric("Role skill match", f"{best['match']}%")
    m4.metric("Skills to prioritise", len(best["gaps"]))

    st.markdown("### Role comparison")
    roles_df = pd.DataFrame([
        {"Target role": item["role"], "Skills match": item["match"], "Skill gaps": ", ".join(item["gaps"]) or "No listed gaps"}
        for item in report["role_matches"]
    ])
    st.dataframe(roles_df, hide_index=True, use_container_width=True, column_config={"Skills match": st.column_config.ProgressColumn("Skills match", min_value=0, max_value=100, format="%d%%")})

    left, right = st.columns(2)
    with left:
        st.markdown("### Your strengths")
        st.write(", ".join(report["strengths"]) if report["strengths"] else "Your ratings are still developing. Focus on building evidence through projects.")
        st.markdown("### Priority skill gaps")
        if best["gaps"]:
            for gap in best["gaps"]:
                st.write(f"• **{gap}** — current level {report['skills'].get(gap, 0)}/5; target level {best['requirements'][gap]}/5")
        else:
            st.success("You meet the listed skill levels for this role. Keep strengthening your portfolio and interview readiness.")
    with right:
        st.markdown("### Recommended sample opportunities")
        sample_df = pd.DataFrame([{"Role": item["role"], "Company (sample)": item["company"], "Location": item["location"], "Match": item["match"], "Gaps": item["gaps"]} for item in report.get("sample_opportunities", [])])
        st.dataframe(sample_df, hide_index=True, use_container_width=True, column_config={"Match": st.column_config.ProgressColumn("Skill match", min_value=0, max_value=100, format="%d%%")})
        st.caption("These are sample records bundled with the project, not confirmed openings.")

    st.markdown("### Resume content draft")
    st.text_input("Suggested resume headline", value=report["resume_headline"], disabled=True)
    st.text_area("Professional summary draft — review and edit before using", value=report["professional_summary"], height=130)

    st.markdown("### Portfolio project ideas")
    for idea in report["project_ideas"]:
        st.write(f"• {idea}")

    st.markdown("### Weekly action plan")
    st.dataframe(pd.DataFrame(report["weekly_plan"]), hide_index=True, use_container_width=True)
    st.markdown("### Application checklist")
    for index, action in enumerate(report["actions"]):
        st.checkbox(action, key=f"blueprint_action_{index}")

    markdown_report = blueprint_to_markdown(report)
    st.download_button("Download complete career blueprint (Markdown)", markdown_report, file_name=f"{profile['name'].replace(' ', '_').lower()}_career_blueprint.md", mime="text/markdown", use_container_width=True)
    st.download_button("Download career blueprint data (JSON)", json.dumps(report, indent=2), file_name="careerpulse_career_blueprint.json", mime="application/json", use_container_width=True)
