def get_resume_strength(score):

    if score >= 90:
        return "⭐⭐⭐⭐⭐", "Excellent Resume"

    elif score >= 75:
        return "⭐⭐⭐⭐", "Good Resume"

    elif score >= 60:
        return "⭐⭐⭐", "Average Resume"

    elif score >= 40:
        return "⭐⭐", "Needs Improvement"

    else:
        return "⭐", "Poor Resume"