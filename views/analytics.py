import pandas as pd
import plotly.express as px
import streamlit as st
from career_logic import recommend_next_steps
from ui_shared import SAMPLE_JOBS, chart_theme, page_heading
from theme import COLORS


def render_analytics():
    page_heading("INSIGHTS / ANALYTICS", "Placement analytics", "Explore the sample opportunity dataset and your own tracked activity.")
    col1,col2,col3=st.columns(3)
    col1.metric("Sample roles",len(SAMPLE_JOBS)); col2.metric("Average sample salary",f"₹{SAMPLE_JOBS['Salary (LPA)'].mean():.2f} LPA"); col3.metric("Tracked applications",len(st.session_state.applications))
    c1,c2=st.columns(2)
    with c1:
        st.markdown("#### Roles by domain")
        fig=px.pie(SAMPLE_JOBS,names="Domain",hole=.55,color_discrete_sequence=[COLORS["violet"],COLORS["teal"],COLORS["amber"]])
        st.plotly_chart(chart_theme(fig),use_container_width=True)
    with c2:
        st.markdown("#### Sample salary distribution")
        fig=px.histogram(SAMPLE_JOBS,x="Salary (LPA)",nbins=6,color_discrete_sequence=[COLORS["violet"]])
        st.plotly_chart(chart_theme(fig),use_container_width=True)
    st.markdown("#### Sample opportunity dataset")
    st.dataframe(SAMPLE_JOBS.drop(columns=["Skills"]),hide_index=True,use_container_width=True)
    st.caption("All opportunity names and salaries are illustrative sample data, not live vacancies or verified market statistics.")


def render_roadmap():
    page_heading("GROW / ROADMAP", "Your career development roadmap", "Turn your skill gaps into achievable learning milestones.")
    for i,task in enumerate(recommend_next_steps(st.session_state.skills)):
        st.checkbox(task, key=f"roadmap_task_{i}")
    st.markdown("#### Suggested weekly routine")
    plan=pd.DataFrame([
        {"Day":"Monday","Activity":"Practise one technical concept","Time":"45 minutes"},
        {"Day":"Tuesday","Activity":"Solve two coding or analytical problems","Time":"45 minutes"},
        {"Day":"Wednesday","Activity":"Improve communication / presentation","Time":"30 minutes"},
        {"Day":"Thursday","Activity":"Build a small portfolio feature","Time":"60 minutes"},
        {"Day":"Friday","Activity":"Review progress and update your profile","Time":"30 minutes"},
    ])
    st.dataframe(plan,hide_index=True,use_container_width=True)
