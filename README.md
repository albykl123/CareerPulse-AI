# CareerPulse AI

**Student Career Intelligence & Placement Readiness Platform** — an individual MCA Python Programming (MCA 411-2) ESE-II project built with Python and Streamlit.

## Run locally (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Features

- Career dashboard with KPIs and interactive charts
- Career Blueprint Builder: guided student inputs generate a career-readiness report, target-role comparison, skill gaps, resume headline and summary draft, portfolio project ideas, weekly action plan, application checklist, and Markdown / JSON exports
- Student profile and proficiency sliders
- Transparent Python skill-readiness and job matching logic
- Searchable, filterable sample opportunities
- Application tracker with CSV export
- Placement analytics and career roadmap
- Consistent CareerPulse theme: Manrope / Inter / DM Mono, warm ivory, navy, violet and teal

## Important data note

The opportunity and salary data are illustrative sample data, not live vacancies. Role matching is a transparent skill-coverage calculation, not an AI hiring prediction. This academic starter stores profile, assessment and application state in the active Streamlit session. It does not provide production authentication or durable multi-user storage. Do not enter sensitive personal information.

See docs/PROJECT_REPORT.md for the report draft and viva preparation checklist.
