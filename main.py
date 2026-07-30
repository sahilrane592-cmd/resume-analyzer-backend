import io
from typing import List

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from PyPDF2 import PdfReader

from utils.text_cleaner import clean_resume
from utils.skill_extractor import extract_skills
from utils.ats_score import calculate_ats_score
from utils.role_predictor import predict_role
from utils.resume_suggestions import get_resume_suggestions
from utils.course_recommender import recommend_courses
from utils.job_matcher import calculate_job_match
from utils.resume_strength import get_resume_strength
from utils.report_generator import generate_report_pdf


class CourseItem(BaseModel):
    skill: str
    course: str


class ReportRequest(BaseModel):
    score: int
    predicted_role: str
    confidence: float
    skills: List[str]
    missing_skills: List[str]
    suggestions: List[str]
    courses: List[CourseItem]

app = FastAPI(title="AI Resume Analyzer API")

# Allow the Flutter app (iOS/Android/web) to call this API from any origin.
# Tighten allow_origins to your real domain once you deploy.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check():
    return {"status": "ok", "message": "Resume Analyzer API is running"}


@app.post("/analyze")
async def analyze_resume(file: UploadFile = File(...)):
    """
    Upload a PDF resume and get back ATS score, predicted role,
    skills found, missing skills, suggestions, and course recommendations.
    Mirrors the original app.py flow, minus the Streamlit UI calls.
    """

    reader = PdfReader(file.file)

    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    cleaned_text = clean_resume(text)
    skills = extract_skills(cleaned_text)
    score, missing_skills = calculate_ats_score(skills)
    predicted_role, confidence = predict_role(cleaned_text)
    suggestions = get_resume_suggestions(score, missing_skills)
    courses = recommend_courses(missing_skills)
    stars, strength_label = get_resume_strength(score)

    return {
        "score": score,
        "predicted_role": predicted_role,
        "confidence": confidence,
        "skills": skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions,
        "courses": [{"skill": s, "course": c} for s, c in courses],
        "resume_strength": {"stars": stars, "label": strength_label},
    }


@app.post("/report")
async def download_report(payload: ReportRequest):
    """
    Takes the same data returned by /analyze (send it straight back)
    and returns a downloadable PDF report, mirroring the original
    report_generator.py content/layout.
    """

    pdf_bytes = generate_report_pdf(
        score=payload.score,
        predicted_role=payload.predicted_role,
        confidence=payload.confidence,
        skills=payload.skills,
        missing_skills=payload.missing_skills,
        suggestions=payload.suggestions,
        courses=[(c.skill, c.course) for c in payload.courses],
    )

    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={
            "Content-Disposition": "attachment; filename=Resume_Analysis_Report.pdf"
        },
    )


@app.post("/match-job")
async def match_job(resume_text: str, job_description: str):
    """
    Optional endpoint: compare resume text against a job description.
    """
    score, matched, missing = calculate_job_match(resume_text, job_description)
    return {"score": score, "matched_keywords": matched, "missing_keywords": missing}
