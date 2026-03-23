import streamlit as st
import PyPDF2

# Page config
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

st.title("📄 AI Resume Analyzer")
st.markdown("### Upload your resume and get smart insights 🚀")

uploaded_file = st.file_uploader("📂 Upload Resume (PDF)", type="pdf")

# Skills list
skills_list = [
    "python", "java", "c++", "sql", "machine learning",
    "data science", "html", "css", "javascript",
    "react", "django", "flask", "fastapi"
]

important_skills = [
    "python", "sql", "machine learning", "data science",
    "html", "css", "javascript", "react"
]

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

def extract_skills(text):
    text = text.lower()
    return list(set([skill for skill in skills_list if skill in text]))

def calculate_score(found_skills):
    return int((len(found_skills) / len(important_skills)) * 100)

def missing_skills(found_skills):
    return [skill for skill in important_skills if skill not in found_skills]

def suggest_roles(skills):
    roles = []
    if "python" in skills:
        roles.append("Python Developer")
    if any(s in skills for s in ["html", "css", "javascript"]):
        roles.append("Web Developer")
    if any(s in skills for s in ["machine learning", "data science"]):
        roles.append("Data Scientist")
    if "sql" in skills:
        roles.append("Database Developer")
    return list(set(roles))

if uploaded_file:
    st.success("✅ Resume uploaded successfully!")

    text = extract_text_from_pdf(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📃 Resume Content")
        st.text_area("Extracted Text", text, height=300)

    skills = extract_skills(text)
    score = calculate_score(skills)
    missing = missing_skills(skills)
    roles = suggest_roles(skills)

    with col2:
        st.subheader("📊 Resume Score")
        st.progress(score)
        st.write(f"### {score} / 100")

    st.markdown("---")

    col3, col4 = st.columns(2)

    with col3:
        st.subheader("🧠 Detected Skills")
        if skills:
            for skill in skills:
                st.markdown(f"- ✅ {skill}")
        else:
            st.warning("No skills detected")

    with col4:
        st.subheader("⚠️ Missing Skills")
        if missing:
            for skill in missing:
                st.markdown(f"- ❌ {skill}")
        else:
            st.success("No major skills missing 🎉")

    st.markdown("---")

    st.subheader("💼 Suggested Job Roles")
    if roles:
        for role in roles:
            st.markdown(f"- 💼 {role}")
    else:
        st.warning("No matching roles found")