import streamlit as st
from ats_analyzer import analyze_resume
from tracker import add_application, update_status, list_applications

st.set_page_config(page_title="OneStop", layout="wide")

st.title("OneStop – ATS Resume Analyzer & Job Tracker")

tab1, tab2 = st.tabs(["ATS Analyzer", "Job Tracker"])

with tab1:
    st.subheader("ATS Resume Analyzer")
    resume = st.text_area("Paste Resume Text", height=200)
    jd = st.text_area("Paste Job Description", height=200)

    if st.button("Analyze"):
        if resume and jd:
            result = analyze_resume(resume, jd)
            st.metric("ATS Score", f"{result['ats_score']}%")
            st.write("Missing Keywords:")
            st.write(result["missing_keywords"])
        else:
            st.warning("Please paste both resume and job description.")

with tab2:
    st.subheader("Add New Application")
    company = st.text_input("Company Name")
    role = st.text_input("Role")

    if st.button("Add Application"):
        if company and role:
            add_application(company, role)
            st.success("Application added")
        else:
            st.warning("Company and role are required.")

    st.subheader("Update Application Status")
    apps = list_applications()
    if apps:
        companies = [a["company"] for a in apps]
        selected_company = st.selectbox("Select Company", companies)
        status = st.selectbox(
            "Status",
            ["Applied", "Interview", "Rejected", "Accepted"]
        )

        if st.button("Update Status"):
            update_status(selected_company, status)
            st.success("Status updated")

    st.subheader("All Applications")
    st.table(apps)
