from reportlab.pdfgen import canvas
import os

os.makedirs("sample_resumes", exist_ok=True)

resumes = {
    "Resume_1": "Python, SQL, Machine Learning, NLP, Deep Learning",
    "Resume_2": "Python, Java, HTML, CSS, JavaScript",
    "Resume_3": "Python, SQL, Data Analysis, Pandas, NumPy"
}

for name, skills in resumes.items():
    pdf = canvas.Canvas(f"sample_resumes/{name}.pdf")
    pdf.drawString(100, 750, f"Candidate: {name}")
    pdf.drawString(100, 720, f"Skills: {skills}")
    pdf.save()

print("Sample resumes generated successfully!")