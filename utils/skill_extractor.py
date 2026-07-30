def extract_skills(text):

    skills = [
        "python",
        "sql",
        "java",
        "c",
        "c++",
        "html",
        "css",
        "javascript",
        "pandas",
        "numpy",
        "matplotlib",
        "scikit-learn",
        "machine learning",
        "deep learning",
        "power bi",
        "excel",
        "streamlit",
        "git",
        "github",
        "aws",
        "azure",
        "docker",
        "flask",
        "tensorflow",
        "opencv",
        "data analysis"
    ]

    found_skills = []

    for skill in skills:
        if skill in text:
            found_skills.append(skill.title())

    return sorted(found_skills)