import pandas as pd
import streamlit as st
from ui_shared import SKILLS, page_heading
from career_logic import readiness_score


def render_profile():
    page_heading("WORKSPACE / PROFILE", "Your student profile", "Add the information used to personalise your career workspace.")
    with st.form("profile_form"):
        name = st.text_input("Full name", st.session_state.student_name)
        courses=["MCA", "BCA", "BBA", "MBA", "B.Sc.", "Other"]
        current=st.session_state.course if st.session_state.course in courses else "MCA"
        course = st.selectbox("Programme", courses, index=courses.index(current))
        specialisation = st.selectbox("Career interest", ["Software Development", "Data Analytics", "Business Operations", "Digital Marketing", "Human Resources", "Still exploring"])
        location = st.text_input("Preferred job location", "Delhi NCR")
        graduation = st.selectbox("Graduation status", ["Currently studying", "Graduated", "Final semester"])
        saved = st.form_submit_button("Save profile", use_container_width=True)
    if saved:
        st.session_state.student_name = name.strip() or "Student"
        st.session_state.course = course
        st.session_state.specialisation = specialisation
        st.session_state.location = location
        st.session_state.graduation = graduation
        st.success("Profile updated for this demo session.")
    st.markdown("#### Profile summary")
    summary={"Name":st.session_state.student_name,"Programme":st.session_state.course,"Interest":st.session_state.get("specialisation","Not selected"),"Location":st.session_state.get("location","Delhi NCR"),"Status":st.session_state.get("graduation","Not selected")}
    st.dataframe(pd.DataFrame([summary]), hide_index=True, use_container_width=True)


def render_assessment():
    page_heading("ASSESSMENT / SKILLS", "Evaluate your skills", "Rate your current proficiency honestly. You can update these values anytime.")
    st.markdown("**Proficiency scale:** 1 = Beginner · 2 = Basic · 3 = Intermediate · 4 = Advanced · 5 = Highly proficient")
    left,right = st.columns(2)
    with st.form("skills_form"):
        for i, skill in enumerate(SKILLS):
            target = left if i % 2 == 0 else right
            with target:
                st.session_state.skills[skill] = st.slider(skill, 1, 5, int(st.session_state.skills[skill]), key=f"skill_{skill}")
        update = st.form_submit_button("Update skill assessment", use_container_width=True)
    if update: st.success("Your skill assessment has been updated.")
    score = readiness_score(st.session_state.skills)
    st.metric("Career readiness score", f"{score}%")
    gaps = [k for k,v in st.session_state.skills.items() if v <= 2]
    if gaps: st.warning("Skills to strengthen: " + ", ".join(gaps))
    else: st.success("Great progress! Keep practising and building projects.")
