def get_resume_suggestions(score, missing_skills):
    """
    Generate resume improvement suggestions based on
    ATS score and missing skills.
    """

    suggestions = []

    # ATS Score Suggestions
    if score >= 90:
        suggestions.append("Excellent resume! Keep it updated with your latest projects.")
    elif score >= 75:
        suggestions.append("Good resume. Add a few more relevant skills to improve your ATS score.")
    elif score >= 60:
        suggestions.append("Average resume. Include more technical skills and projects.")
    else:
        suggestions.append("Your ATS score is low. Add relevant skills, certifications, and projects.")

    # Missing Skill Suggestions
    if "Python" in missing_skills:
        suggestions.append("Learn Python programming and add Python projects.")

    if "SQL" in missing_skills:
        suggestions.append("Practice SQL and include database-related projects.")

    if "Pandas" in missing_skills:
        suggestions.append("Learn Pandas for data analysis.")

    if "NumPy" in missing_skills:
        suggestions.append("Learn NumPy for numerical computing.")

    if "Machine Learning" in missing_skills:
        suggestions.append("Study Machine Learning algorithms and build ML projects.")

    if "Power Bi" in missing_skills:
        suggestions.append("Create Power BI dashboards and mention them in your resume.")

    if "Excel" in missing_skills:
        suggestions.append("Improve your Excel skills for data analysis.")

    if "Git" in missing_skills:
        suggestions.append("Learn Git & GitHub and upload your projects.")

    if "Streamlit" in missing_skills:
        suggestions.append("Build web applications using Streamlit.")

    # General Suggestions
    suggestions.append("Add strong academic or personal projects.")
    suggestions.append("Include relevant certifications.")
    suggestions.append("Write a professional resume summary.")
    suggestions.append("Quantify your achievements wherever possible.")

    return suggestions