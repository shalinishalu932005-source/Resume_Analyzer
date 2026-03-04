import streamlit as st
import os

# Import your project modules
from src.resume_parser import extract_text
from src.text_preprocessing import preprocess_text
from src.skill_extractor import extract_skills
from src.similarity_score import calculate_similarity
from src.scoring_system import calculate_skill_score, calculate_final_score

st.set_page_config(page_title="Resume Analyzer", layout="wide")

st.title("📄 Resume Analyzer System")
st.write("Analyze resumes and match them with job descriptions using NLP & ML")

# Upload Resume
uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])

# Job Description Input
job_description = st.text_area("Paste Job Description Here")

if uploaded_file is not None and job_description != "":

    # Save uploaded file temporarily
    file_path = os.path.join("data", uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Step 1: Extract Resume Text
    resume_text = extract_text(file_path)

    # Step 2: Preprocess Text
    processed_resume = preprocess_text(resume_text)
    processed_jd = preprocess_text(job_description)

    # Step 3: Extract Skills
    resume_skills = extract_skills(processed_resume)
    jd_skills = extract_skills(processed_jd)

    # Step 4: Similarity Score
    similarity_score = calculate_similarity(processed_resume, processed_jd)

    # Step 5: Missing Skills
    missing_skills = list(set(jd_skills) - set(resume_skills))

    # Step 6: Skill Score
    skill_score, matched_skills = calculate_skill_score(resume_skills, jd_skills)

    # Step 7: Final Score
    final_score = calculate_final_score(skill_score, similarity_score)

    # ---------------- Display Results ---------------- #

    st.subheader("📊 Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Match Percentage", f"{similarity_score} %")

    with col2:
        st.metric("Final Resume Score", f"{round(final_score, 2)} / 100")

    st.subheader("✅ Extracted Skills from Resume")
    st.write(resume_skills)

    st.subheader("❌ Missing Skills")
    st.write(missing_skills)

    if similarity_score > 0.75:
        st.success("Great match! Your resume fits this job well.")
    elif similarity_score > 0.5:
        st.warning("Moderate match. Consider improving your resume.")
    else:
        st.error("Low match. Add more relevant skills.")

