import streamlit as st
import pandas as pd

from resume_parser import extract_text
from resume_ranker import rank_resumes
from skill_extractor import extract_skills

st.set_page_config(
    page_title="AI Resume Ranker",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI-Powered Resume Ranker")
st.write("Analyze and rank resumes using NLP and TF-IDF.")

st.sidebar.title("Navigation")
st.sidebar.write("AI Resume Ranker")

st.subheader("1. Enter Job Description")

job_description = st.text_area(
    "Job Description",
    placeholder="Enter required skills: Python, SQL, Machine Learning...",
    height=150
)

st.subheader("2. Upload Resumes")

uploaded_files = st.file_uploader(
    "Upload PDF resumes",
    type=["pdf"],
    accept_multiple_files=True
)

if st.button("Analyze and Rank Resumes"):

    if not job_description.strip():
        st.warning("Please enter a job description.")

    elif not uploaded_files:
        st.warning("Please upload at least one PDF resume.")

    else:
        required_skills = extract_skills(job_description)

        if not required_skills:
            st.warning("No supported skills found in the job description.")

        else:
            resumes = []

            for file in uploaded_files:
                try:
                    text = extract_text(file)

                    if text:
                        resumes.append({
                            "name": file.name,
                            "text": text
                        })
                    else:
                        st.warning(f"No readable text in {file.name}")

                except Exception:
                    st.warning(f"Could not read {file.name}")

            if resumes:
                results = rank_resumes(job_description, resumes)

                df = pd.DataFrame(results)

                st.success("Resume analysis completed!")

                st.subheader("3. Required Skills")
                st.write(", ".join(required_skills))

                st.subheader("4. Ranking Results")
                st.dataframe(df, use_container_width=True)

                st.subheader("5. Match Score Chart")
                st.bar_chart(
                    df.set_index("Resume")["Match Score"]
                )

                st.subheader("6. Download Report")

                csv = df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    label="Download Ranking Report",
                    data=csv,
                    file_name="resume_ranking.csv",
                    mime="text/csv"
                )

st.caption(
    "Educational decision-support tool. "
    "Scores require human review and should not determine hiring decisions."
)