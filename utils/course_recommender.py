def recommend_courses(missing_skills):

    course_dict = {
        "Python": "Python for Everybody",
        "SQL": "SQL for Data Analysis",
        "Pandas": "Data Analysis with Pandas",
        "NumPy": "NumPy Essentials",
        "Machine Learning": "Machine Learning Specialization",
        "Power Bi": "Microsoft Power BI Learning Path",
        "Excel": "Advanced Excel for Data Analytics",
        "Git": "Git & GitHub Crash Course",
        "Streamlit": "Build Web Apps with Streamlit"
    }

    recommendations = []

    for skill in missing_skills:
        if skill in course_dict:
            recommendations.append(
                (skill, course_dict[skill])
            )

    return recommendations