def calculate_ats_score(found_skills):

    required_skills = [
        "Python",
        "SQL",
        "Pandas",
        "NumPy",
        "Machine Learning",
        "Data Analysis",
        "Power Bi",
        "Excel",
        "Git",
        "Streamlit"
    ]

    matched = 0

    for skill in required_skills:
        if skill in found_skills:
            matched += 1

    score = (matched / len(required_skills)) * 100

    missing_skills = []

    for skill in required_skills:
        if skill not in found_skills:
            missing_skills.append(skill)

    return round(score), missing_skills