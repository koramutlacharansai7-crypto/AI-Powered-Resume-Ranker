import re

SKILLS = [
    "Python", "Java", "C++", "SQL", "HTML", "CSS",
    "JavaScript", "Machine Learning", "Deep Learning",
    "NLP", "TensorFlow", "PyTorch", "Pandas",
    "NumPy", "Scikit-learn", "Streamlit", "Flask",
    "Django", "Git", "GitHub", "Docker", "AWS",
    "Data Analysis", "Computer Vision"
]


def extract_skills(text):
    skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            skills.append(skill.lower())

    return sorted(skills)