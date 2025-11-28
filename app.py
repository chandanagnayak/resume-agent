import streamlit as st
import os
from google import genai
import PyPDF2

# ----------------------------
# Load API key securely from environment variable
# ----------------------------
api_key = os.getenv("GENAI_API_KEY")
if not api_key:
    st.error("Please set the GENAI_API_KEY environment variable!")
    st.stop()

client = genai.Client(api_key=api_key)
selected_model = "models/gemini-2.5-flash"
st.info(f"Using model: {selected_model}")

# ----------------------------
# Function to extract text from PDF
# ----------------------------
def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text.strip()

# ----------------------------
# Function to analyze resume
# ----------------------------
def analyze_resume(resume_text, job_desc):
    prompt = f"""
Resume:
{resume_text}

Job Description:
{job_desc}

Provide a short evaluation of suitability, key strengths, and recommendations.
""".strip()

    try:
        response = client.models.generate_content(
            model=selected_model,
            contents=prompt
        )
        return response.text
    except genai.errors.ClientError as e:
        st.error(f"Error: {e}")
        return None

# ----------------------------
# Streamlit UI
# ----------------------------
st.title("Resume Analyzer AI")

# Upload PDF resume
uploaded_file = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])
job_desc = st.text_area("Paste Job Description Here", height=200)

if st.button("Analyze"):
    if not uploaded_file or not job_desc:
        st.warning("Please provide both resume (PDF) and job description.")
    else:
        with st.spinner("Extracting and analyzing resume..."):
            resume_text = extract_text_from_pdf(uploaded_file)
            result = analyze_resume(resume_text, job_desc)
            if result:
                st.subheader("Analysis Result")
                st.write(result)
