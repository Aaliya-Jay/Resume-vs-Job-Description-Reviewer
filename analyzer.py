# analyzer.py

import re

# Define the skills
ALL_SKILLS = [
    "Python", "R", "SQL", "Excel", "Power BI", "Tableau", "Machine Learning",
    "Deep Learning", "Data Analysis", "Data Visualization", "Pandas",
    "NumPy", "Scikit-learn", "TensorFlow", "PyTorch", "Keras", "Git",
    "GitHub", "APIs", "AWS", "Azure", "GCP", "Docker", "Kubernetes",
    "ETL", "Data Cleaning", "Feature Engineering", "Analytics", "Predictive Modeling",
    "Statistical Analysis", "Reporting", "Dashboards", "Teamwork", "Problem Solving",
    "Communication", "Project Management", "Business Intelligence", "Stakeholder Management",
    "Data Integration", "Data Wrangling", "Time Series Analysis", "Jupyter Notebooks",
    "LLMs", "Natural Language Processing", "Spark", "Hadoop", "NoSQL", "MongoDB",
    "Cassandra", "Containerization", "Automation", "Decision Making", "Attention to Detail",
    "Collaboration", "Version Control", "Regression Analysis", "SQL Optimization",
    "Query Tuning", "AI Model Deployment", "Dashboarding", "Critical Thinking"
]

def clean_text(text):
    """Lowercase and remove extra spaces"""
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

def analyze_resume(resume_text, job_text):
    """Compare resume and job description for skill matching with whole word check"""
    resume_text_clean = clean_text(resume_text)
    job_text_clean = clean_text(job_text)
    
    matched_skills = []
    missing_skills = []

    for skill in ALL_SKILLS:
        # Create regex to match whole words (case-insensitive)
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        in_resume = re.search(pattern, resume_text_clean)
        in_job = re.search(pattern, job_text_clean)

        if in_job:
            if in_resume:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)
    
    match_score = round(len(matched_skills) / (len(matched_skills) + len(missing_skills)) * 100, 2) if (matched_skills + missing_skills) else 0
    
    suggestions = (
        f"Add missing skills: {', '.join(missing_skills[:10])}" +
        ("..." if len(missing_skills) > 10 else "") +
        ". Highlight projects demonstrating these skills."
    )
    
    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }