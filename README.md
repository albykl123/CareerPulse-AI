# CareerPulse AI

Student Career Intelligence & Placement Readiness Platform — an individual MCA Python Programming (MCA 411-2) ESE-II project built with Python and Streamlit.

The platform provides a career dashboard, student skill assessment, opportunity matching, application tracking, placement analytics, a career roadmap, and PDF/CSV exports.

## Run locally

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Technology
Python 3.11+, Streamlit, Pandas, Plotly, NumPy, SQLite/session-state demo data and ReportLab.

## Data note
Sample opportunities and salary ranges are illustrative and not live vacancies. The starter uses session-scoped demo data; persistent multi-user accounts and production database storage are future deployment hardening tasks.

See `docs/PROJECT_REPORT.md` for the academic report draft.