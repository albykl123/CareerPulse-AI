import pandas as pd
import plotly.express as px
import streamlit as st
from career_logic import readiness_score
from ui_shared import SAMPLE_JOBS, chart_theme, page_heading
from theme import COLORS


def render_dashboard():
    skills = st.session_state.skills
    score = readiness_score(skills)
    page_heading("OVERVIEW / DASHBOARD", f"Welcome back, {st.session_state.student_name} 👋", "A snapshot of your career preparation and opportunities.")
    a,b,c,d = st.columns(4)
    a.metric("Career readiness", f"{score}%", "Self-assessment")
    b.metric("Sample opportunities", len(SAMPLE_JOBS), "Illustrative data")
    c.metric("Applications tracked", len(st.session_state.applications))
    d.metric("Skills assessed", len([x for x in skills.values() if x > 0]))
    st.markdown("### Your career overview")
    left,right = st.columns([1.15, .85])
    with left:
        st.markdown('<div class="cp-card"><div class="cp-eyebrow">CAREER INSIGHT</div><h3>Progress is built one skill at a time.</h3><p class="cp-muted">Explore roles that align with your current strengths, identify gaps and track your next steps.</p></div>', unsafe_allow_html=True)
        st.markdown("#### Opportunities by domain")
        counts = SAMPLE_JOBS.groupby("Domain").size().reset_index(name="Open roles")
        fig=px.bar(counts, x="Domain", y="Open roles", color="Domain", color_discrete_sequence=[COLORS["violet"], COLORS["teal"], COLORS["amber"]])
        st.plotly_chart(chart_theme(fig), use_container_width=True)
    with right:
        st.markdown("#### Your skill profile")
        skill_df = pd.DataFrame({"Skill": list(skills.keys()), "Level": list(skills.values())}).sort_values("Level")
        fig=px.bar(skill_df.tail(6), x="Level", y="Skill", orientation="h", color_discrete_sequence=[COLORS["violet"]], range_x=[0,5])
        st.plotly_chart(chart_theme(fig), use_container_width=True)
        st.info("Your readiness score is a self-assessment indicator, not a hiring prediction.")
