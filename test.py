from utils.docx_reader import extract_text_from_docx
from utils.image_reader import extract_text_from_image
from utils.pdf_reader import extract_text_from_pdf
from utils.preprocess import preprocess_text
from utils.similarity import calculate_similarity


# Extract resume text
resume_text = extract_text_from_pdf("sample_resume.pdf")

# Preprocess resume
cleaned_resume = preprocess_text(resume_text)


# Job Description
job_description = """
Looking for a Data Scientist with experience in:
Python,
Machine Learning,
Data Analysis,
Statistical Testing,
Communication Skills
"""

# Preprocess job description
cleaned_job = preprocess_text(job_description)


# Calculate similarity
score = calculate_similarity(
    cleaned_resume,
    cleaned_job
)

print(f"Resume Match Score: {score}%")


pdf_text = extract_text_from_pdf("sample_resume.pdf")

cleaned_text = preprocess_text(pdf_text)
print("PDF TEXT:")
print(cleaned_text)

# PDF Test
# pdf_text = extract_text_from_pdf("sample_resume.pdf")
# print("PDF TEXT:")
# print(pdf_text)


# DOCX Test
docx_text = extract_text_from_docx("sample_resume.docx")
print("DOCX TEXT:")
print(docx_text)


# IMAGE Test
image_text = extract_text_from_image("sample_resume.png")
print("IMAGE TEXT:")
print(image_text)