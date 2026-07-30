import io
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_report_pdf(
    score,
    predicted_role,
    confidence,
    skills,
    missing_skills,
    suggestions,
    courses,
):
    """
    Builds the PDF report in memory and returns the raw bytes.
    Same content/layout as the original Streamlit report_generator.py,
    minus the st.download_button (that UI concern now lives in the
    FastAPI response / Flutter app instead).

    `courses` is expected as a list of (skill, course) tuples, matching
    course_recommender.py's return format.
    """

    styles = getSampleStyleSheet()
    buffer = io.BytesIO()

    doc = SimpleDocTemplate(buffer)
    story = []

    story.append(Paragraph("<b><font size='20'>AI Resume Analysis Report</font></b>", styles["Title"]))

    story.append(Paragraph(f"<b>ATS Score:</b> {score}%", styles["BodyText"]))
    story.append(Paragraph(f"<b>Predicted Role:</b> {predicted_role}", styles["BodyText"]))
    story.append(Paragraph(f"<b>Confidence:</b> {confidence}%", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Skills Found</b>", styles["Heading2"]))
    for skill in skills:
        story.append(Paragraph(f"• {skill}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Missing Skills</b>", styles["Heading2"]))
    for skill in missing_skills:
        story.append(Paragraph(f"• {skill}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Resume Suggestions</b>", styles["Heading2"]))
    for suggestion in suggestions:
        story.append(Paragraph(f"• {suggestion}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Recommended Courses</b>", styles["Heading2"]))
    for skill, course in courses:
        story.append(Paragraph(f"• {skill}: {course}", styles["BodyText"]))

    doc.build(story)

    pdf_bytes = buffer.getvalue()
    buffer.close()

    return pdf_bytes
