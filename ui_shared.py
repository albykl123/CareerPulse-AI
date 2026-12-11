"""Shared data and presentation helpers used by CareerPulse pages."""
import pandas as pd
import streamlit as st
from theme import COLORS

SKILLS = ["Python", "SQL", "Excel", "Communication", "Problem Solving", "Power BI", "Java", "Web Development"]
SAMPLE_JOBS = pd.DataFrame([
    {"Company":"Northstar Analytics", "Role":"Junior Python Developer", "Domain":"Development", "Location":"Noida", "Salary (LPA)":3.6, "Skills":{"Python":4,"SQL":3,"Problem Solving":3}},
    {"Company":"BrightPath Consulting", "Role":"Data Analyst Trainee", "Domain":"Analytics", "Location":"Delhi NCR", "Salary (LPA)":3.2, "Skills":{"Excel":4,"SQL":3,"Power BI":3}},
    {"Company":"PixelForge Labs", "Role":"Frontend Developer Intern", "Domain":"Development", "Location":"Remote", "Salary (LPA)":2.8, "Skills":{"Web Development":4,"Java":2,"Problem Solving":3}},
    {"Company":"PeopleFirst Services", "Role":"Business Operations Associate", "Domain":"Operations", "Location":"Gurugram", "Salary (LPA)":3.0, "Skills":{"Excel":3,"Communication":4,"Problem Solving":3}},
    {"Company":"FinEdge Systems", "Role":"Reporting Analyst", "Domain":"Analytics", "Location":"Noida", "Salary (LPA)":3.8, "Skills":{"SQL":4,"Excel":4,"Power BI":3}},
    {"Company":"CodeHarbour", "Role":"Python Automation Trainee", "Domain":"Development", "Location":"Hybrid", "Salary (LPA)":3.4, "Skills":{"Python":4,"Problem Solving":4,"SQL":2}},
])


def page_heading(section: str, title: str, subtitle: str) -> None:
    st.markdown(f'<div class="cp-eyebrow">{section}</div>', unsafe_allow_html=True)
    st.title(title)
    st.caption(subtitle)


def chart_theme(fig):
    fig.update_layout(template="plotly_white", font_family="Inter", paper_bgcolor="white", plot_bgcolor="white",
                      margin=dict(l=20, r=20, t=45, b=20), legend_title_text="")
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(gridcolor="#EEEDE9")
    return fig
