# Resume-Agent

**Resume-Agent** is an AI-powered web application that analyzes resumes against a job description and provides actionable insights. It leverages Google’s Generative AI (`gemini-2.5-flash` model) to evaluate candidates’ strengths, weaknesses, and suitability for a role.

---

## Features

- **PDF Resume Upload**: Upload multi-page PDF resumes for analysis.
- **Job Description Input**: Compare resumes against specific job requirements.
- **AI-Powered Evaluation**: Generates concise feedback including strengths, key skills, and recommendations.
- **Streamlit Interface**: Clean and interactive UI for real-time analysis.
- **Error Handling**: Gracefully handles API quota issues and invalid inputs.

---

## Technology Stack

- **Frontend & Deployment**: Streamlit  
- **Backend & AI Integration**: Python + Google GenAI API (`gemini-2.5-flash`)  
- **PDF Processing**: PyPDF2  
- **Version Control**: Git & GitHub  

---

## How to Run Locally

1. Clone the repository:
    ```bash
    git clone https://github.com/YOUR_USERNAME/resume-agent.git
    cd resume-agent
    ```
2. Install dependencies:
    ```bash
    python3 -m pip install -r requirements.txt
    ```
3. Set your Google GenAI API key as an environment variable:
    ```bash
    export GENAI_API_KEY="YOUR_API_KEY_HERE"
    ```
4. Run the Streamlit app:
    ```bash
    python3 -m streamlit run app.py
    ```
5. Open the URL shown in your terminal (usually `http://localhost:8501`) to use the app.

---

## Usage

1. Upload a PDF resume.
2. Paste the job description.
3. Click **Analyze**.
4. View the AI-generated analysis including suitability, strengths, and recommendations.

---

## Future Enhancements

- Extract structured sections like **skills, experience, education**.  
- Calculate a **match score** between resume and job description.  
- Support multiple resume formats (`.docx`, `.txt`).  
- Allow users to **download analysis reports** as PDF or TXT.  

---

## Demo

Once deployed on Streamlit Cloud, a live demo can be accessed at:  
`https://your-app-name.streamlit.app`  

---

## License

MIT License
