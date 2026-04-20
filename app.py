# app.py

import streamlit as st
from analyzer import analyze_resume
from PyPDF2 import PdfReader
import docx

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
    <style>
    body {
        background-color: #2a004d;
        color: #f2e6ff;
    }
    .stButton>button {
        background-color: #ff66cc;
        color: white;
    }
    .stTextArea textarea, .stTextInput input {
        background-color: #e6ccff;
        color: #2a004d;
        border-radius: 10px;
    }
    .stFileUploader>div {
        background-color: #cc99ff;
        border-radius: 10px;
        padding: 10px;
    }
    .stMarkdown {
        color: #f2e6ff;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📊 AI Resume Screener")
st.write("Upload a resume and paste a job description to see skill match.")

# ---------- JOB DESCRIPTION INPUT ----------
job_desc = st.text_area(
    "Enter Job Description",
    height=300,
    placeholder="Paste full job description or just skills here..."
)

# ---------- RESUME UPLOAD ----------
uploaded_file = st.file_uploader(
    "Upload Resume (PDF or DOCX)",
    type=["pdf", "docx"]
)

def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + " "
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + " "
    return text

if uploaded_file and job_desc:
    # Extract text
    if uploaded_file.type == "application/pdf":
        resume_text = extract_text_from_pdf(uploaded_file)
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        resume_text = extract_text_from_docx(uploaded_file)
    else:
        st.error("Unsupported file type.")
        st.stop()
    
    # Analyze
    result = analyze_resume(resume_text, job_desc)
    
    # ---------- DISPLAY RESULTS ----------
    st.subheader("✅ Match Score")
    st.metric(label="Match Score", value=f"{result['match_score']}%")
    
    st.subheader("📄 Match Summary")
    st.markdown(f"**Matched Skills ({len(result['matched_skills'])}):** {', '.join(result['matched_skills'])}")
    st.markdown(f"**Missing Skills ({len(result['missing_skills'])}):** {', '.join(result['missing_skills'])}")
    
    st.subheader("💡 Suggestions")
    st.markdown(result['suggestions'])