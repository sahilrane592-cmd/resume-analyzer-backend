import re


def calculate_job_match(resume_text, job_description):
    """
    Compare resume text with a job description and
    calculate a simple ATS match score.
    """

    # Clean text
    resume_words = set(re.findall(r"\b[a-zA-Z0-9+#.-]+\b", resume_text.lower()))
    job_words = set(re.findall(r"\b[a-zA-Z0-9+#.-]+\b", job_description.lower()))

    # Remove very short words
    job_words = {word for word in job_words if len(word) > 2}

    matched = sorted(resume_words.intersection(job_words))
    missing = sorted(job_words.difference(resume_words))

    if len(job_words) == 0:
        score = 0
    else:
        score = round((len(matched) / len(job_words)) * 100)

    return score, matched, missing