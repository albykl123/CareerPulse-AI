"""CareerPulse AI: Student Career Intelligence & Placement Readiness Platform."""
import streamlit as st
from theme import apply_theme
from ui_shared import SKILLS
from views.dashboard import render_dashboard
from views.student import render_profile, render_assessment
from views.jobs import render_opportunities, render_tracker
from views.analytics import render_analytics, render_roadmap
from views.builder import render_builder

st.set_page_config(page_title="CareerPulse AI", page_icon="🎯", layout="wide", initial_sidebar_state="expanded")
apply_theme()

if "skills" not in st.session_state:
    st.session_state.skills = {skill: 2 for skill in SKILLS}
if "applications" not in st.session_state:
    st.session_state.applications = []
if "student_name" not in st.session_state:
    st.session_state.student_name = "Student"
if "course" not in st.session_state:
    st.session_state.course = "MCA"

PAGES = [
    "Dashboard",
    "Career Builder",
    "My Profile",
    "Skill Assessment",
    "Opportunities",
    "Application Tracker",
    "Placement Analytics",
    "Career Roadmap",
]

with st.sidebar:
    st.markdown("<div style='padding:10px 0 22px'><div style='font:800 27px Manrope;color:white'>◈ CareerPulse</div><div style='font-size:10px;letter-spacing:2px;color:#B5C0D2'>CAREER INTELLIGENCE</div></div>", unsafe_allow_html=True)
    st.caption("YOUR CAREER COMMAND CENTRE")
    page = st.radio("WORKSPACE", PAGES, key="workspace_page", label_visibility="collapsed")
    st.markdown("---")
    st.caption("ESE-II · MCA 411-2 · Python + Streamlit")
    st.caption("Demo workspace · Illustrative data")

if page == "Dashboard":
    render_dashboard()
elif page == "Career Builder":
    render_builder()
elif page == "My Profile":
    render_profile()
elif page == "Skill Assessment":
    render_assessment()
elif page == "Opportunities":
    render_opportunities()
elif page == "Application Tracker":
    render_tracker()
elif page == "Placement Analytics":
    render_analytics()
elif page == "Career Roadmap":
    render_roadmap()

st.markdown("---")
st.caption("CareerPulse AI · Python Programming ESE-II · Demo data is illustrative. Profile and tracker entries are stored only in the active Streamlit session in this academic starter.")
