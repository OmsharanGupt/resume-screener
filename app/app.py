import streamlit as st

from utils.pdf_reader import extract_text_from_pdf
from utils.docx_reader import extract_text_from_docx
from utils.image_reader import extract_text_from_image
from utils.skill_extractor import extract_skills
from utils.preprocess import preprocess_text
from utils.similarity import calculate_similarity
from utils.recommendation import generate_recommendations

st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="📄",
    layout="centered"
)

st.title("📄 AI Resume Screening System")

st.sidebar.title("📌 About")

st.sidebar.info(
    """
    AI Resume Screening System\n

    Features:\n
    ✅ Resume Parsing\n
    ✅ OCR Support\n
    ✅ Skill Matching\n
    ✅ ATS Scoring\n
    ✅ NLP Processing
    """
)

st.write(
    "Upload your resume and compare it with the job description."
)


# Upload Resume
uploaded_resume = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx", "png", "jpg", "jpeg"]
)


# Job Description
job_description = st.text_area(
    "Enter Job Description"
)


# Analyze Button
if st.button("Analyze Resume"):

    if uploaded_resume and job_description:

        file_name = uploaded_resume.name.lower()

        # Extract text based on file type
        if file_name.endswith(".pdf"):

            resume_text = extract_text_from_pdf(
                uploaded_resume
            )

        elif file_name.endswith(".docx"):

            resume_text = extract_text_from_docx(
                uploaded_resume
            )

        elif (
            file_name.endswith(".png")
            or file_name.endswith(".jpg")
            or file_name.endswith(".jpeg")
        ):

            resume_text = extract_text_from_image(
                uploaded_resume
            )

        else:
            st.error("Unsupported file type")
            st.stop()


        # Check extracted text quality
        if len(resume_text.strip()) < 50:

            st.error(
                "Very little text could be extracted from the resume. "
                "Try a clearer PDF/image or simpler DOCX file."
            )

            st.stop()

        # Preprocess
        cleaned_resume = preprocess_text(
            resume_text
        )

        cleaned_job = preprocess_text(
            job_description
        )

        # Similarity score
        score = calculate_similarity(
            cleaned_resume,
            cleaned_job
        )

        # Display score
        st.success(
            f"Resume Match Score: {score}%"
        )

        st.progress(int(score))

        # Extract skills
        resume_skills = extract_skills(resume_text)

        job_skills = extract_skills(job_description)

        # Matching skills
        matched_skills = list(
            set(resume_skills) & set(job_skills)
        )

        missing_skills = list(
            set(job_skills) - set(resume_skills)
        )

        


        # Display matched skills
        st.subheader("✅ Matched Skills")

        if matched_skills:

            for skill in matched_skills:
                st.write(f"✔ {skill}")

        else:
            st.write("No matching skills found.")


        # Display missing skills
        st.subheader("❌ Missing Skills")

        if missing_skills:

            for skill in missing_skills:
                st.write(f"✘ {skill}")

        else:
            st.write("No missing skills.")


        # Generate recommendations
        recommendations = generate_recommendations(
            missing_skills
        )

        st.subheader("🤖 AI Recommendations")

        for rec in recommendations:
            st.write(f"💡 {rec}")

            

        # Show extracted text
        with st.expander("View Extracted Resume Text"):
            st.subheader("Extracted Resume Text")
            st.write(resume_text)

        # Resume statistics
        word_count = len(resume_text.split())

        st.subheader("📊 Resume Statistics")

        st.write(f"Total Words: {word_count}")
        st.write(f"Skills Found: {len(resume_skills)}")
        st.write(f"Matched Skills: {len(matched_skills)}")


    else:
        st.warning(
            "Please upload resume and enter job description."
        )