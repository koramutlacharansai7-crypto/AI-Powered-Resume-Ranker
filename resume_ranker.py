from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skill_extractor import extract_skills


def rank_resumes(job_description, resumes):

    required_skills = extract_skills(job_description)

    if not required_skills:
        return []

    documents = [" ".join(required_skills)]

    for resume in resumes:
        skills = extract_skills(resume["text"])
        documents.append(" ".join(skills))

    vectorizer = TfidfVectorizer(
        token_pattern=r"(?u)\b[\w+#-]+\b"
    )
    vectors = vectorizer.fit_transform(documents)

    scores = cosine_similarity(
        vectors[0:1], vectors[1:]
    )[0]

    results = []

    for i, resume in enumerate(resumes):

        skills = extract_skills(resume["text"])

        matched = sorted(set(required_skills) & set(skills))
        missing = sorted(set(required_skills) - set(skills))

        results.append({
            "Resume": resume["name"],
            "Match Score": round(scores[i] * 100, 2),
            "Matched Skills": ", ".join(matched),
            "Missing Skills": ", ".join(missing)
        })

    return sorted(
        results,
        key=lambda x: x["Match Score"],
        reverse=True
    )