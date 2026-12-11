# CareerPulse AI — Project Report Draft

## 1. Introduction
CareerPulse AI is an interactive career intelligence and placement-readiness application developed with Python and Streamlit. It provides a single workspace for a student to assess skills, explore illustrative job opportunities, compare skills with role requirements, track applications and review career analytics.

## 2. Objectives
- Build an interactive Python web application that addresses a student employability problem.
- Use Streamlit text, input, data-display and visualisation components.
- Demonstrate Python functions, dictionaries, lists, Pandas dataframes and scoring algorithms.
- Present career information in a clear and consistent interface.
- Allow student-entered information to be converted into a structured, downloadable career plan.

## 3. Application design and workflow
The sidebar provides a single, explicit navigation menu for Dashboard, Career Builder, My Profile, Skill Assessment, Opportunities, Application Tracker, Placement Analytics and Career Roadmap. Students can enter academic details, career targets, preferred locations, skill ratings, projects, experience and certifications. The Career Blueprint Builder processes these inputs and produces a readiness score, target-role comparison, skill gaps, resume headline and summary draft, project ideas, sample opportunity matches, a weekly action plan and an application checklist.

## 4. Streamlit components used
st.set_page_config, st.title, st.header, st.subheader, st.markdown, st.caption, st.metric, st.radio, st.multiselect, st.selectbox, st.slider, st.text_input, st.text_area, st.date_input, st.checkbox, st.form, st.form_submit_button, st.dataframe, st.plotly_chart, st.download_button, st.columns and st.sidebar.

## 5. Python logic
The career_logic.py module calculates a readiness score from proficiency ratings, computes transparent role-match percentages, identifies skill gaps, and builds an exportable career blueprint. The match score measures skill coverage only; it is not a hiring prediction. Career blueprint exports are available in Markdown and JSON.

## 6. Visualisation
The dashboard shows role counts by domain and a student skill profile. Placement Analytics adds a domain-distribution doughnut chart and sample salary histogram. All sample vacancy and salary data are illustrative.

## 7. Testing
The scoring and career-blueprint export functions are covered by unit tests in tests/test_career_logic.py. Before submission, launch the application locally, navigate through each module, test form validation and report downloads, add an application, and verify CSV export.

## 8. Limitations and future work
This academic starter keeps user-entered data in Streamlit session state and does not provide production authentication or durable multi-user storage. Sample opportunities and salaries are illustrative, not live vacancies. The role matcher is a transparent rule-based skill comparison, not a generative AI model or hiring prediction. Future work may add authenticated student/admin roles, a managed relational database, validated live opportunity feeds, consent and privacy controls, resume parsing with user approval, and a more advanced recommendation engine.

## 9. Screenshots to include
Capture the Dashboard, Career Builder input form and generated report, Profile, Skill Assessment, Opportunities, Application Tracker, Placement Analytics and Career Roadmap pages after running the application. Add the screenshots to the final report before submission.

## 10. Conclusion
CareerPulse AI demonstrates how Python and Streamlit can be used to develop a functional, interactive student career-readiness application with structured data, input widgets, transparent recommendation algorithms, downloadable reports and visual analytics.
