from datetime import date
import pandas as pd
import streamlit as st
from career_logic import match_score, skill_gaps
from ui_shared import SAMPLE_JOBS, page_heading


def render_opportunities():
    page_heading("DISCOVER / OPPORTUNITIES", "Find your next opportunity", "Explore illustrative fresher roles and compare them with your self-assessed skills.")
    f1,f2,f3 = st.columns(3)
    domain = f1.selectbox("Domain", ["All"] + sorted(SAMPLE_JOBS.Domain.unique()))
    location = f2.selectbox("Location", ["All"] + sorted(SAMPLE_JOBS.Location.unique()))
    min_match = f3.slider("Minimum match", 0, 100, 0, 5)
    rows=[]
    for _, job in SAMPLE_JOBS.iterrows():
        pct=match_score(st.session_state.skills, job.Skills)
        rows.append({"Company":job.Company,"Role":job.Role,"Domain":job.Domain,"Location":job.Location,"Salary (LPA)":job["Salary (LPA)"],"Match":pct,"Skill gaps":", ".join(skill_gaps(st.session_state.skills,job.Skills)) or "None"})
    result=pd.DataFrame(rows)
    if domain!="All": result=result[result.Domain==domain]
    if location!="All": result=result[result.Location==location]
    result=result[result.Match>=min_match].sort_values("Match",ascending=False)
    st.caption(f"{len(result)} matching sample roles · Compatibility is indicative, not a hiring guarantee.")
    st.dataframe(result, hide_index=True, use_container_width=True, column_config={"Match":st.column_config.ProgressColumn("Skill match",min_value=0,max_value=100,format="%d%%"),"Salary (LPA)":st.column_config.NumberColumn(format="%.1f")})


def render_tracker():
    page_heading("TRACK / APPLICATIONS", "Your application tracker", "Record applications and keep your search organised.")
    with st.form("application_form"):
        c1,c2 = st.columns(2)
        company=c1.text_input("Company name")
        role=c2.text_input("Role / position")
        c3,c4 = st.columns(2)
        status=c3.selectbox("Application status", ["Applied","Shortlisted","Interview","Selected","Rejected"])
        applied=c4.date_input("Application date", value=date.today())
        add=st.form_submit_button("Add application", use_container_width=True)
    if add:
        if company.strip() and role.strip():
            st.session_state.applications.append({"Company":company.strip(),"Role":role.strip(),"Status":status,"Date":applied.isoformat()})
            st.success("Application added to this session.")
        else: st.error("Please enter both company and role.")
    if st.session_state.applications:
        df=pd.DataFrame(st.session_state.applications)
        st.dataframe(df, hide_index=True, use_container_width=True)
        st.download_button("Download application history (CSV)", df.to_csv(index=False).encode("utf-8"), "careerpulse_applications.csv", "text/csv")
    else: st.info("No applications recorded yet. Add your first application above.")
