import os
import shutil
import uuid

import crud
import schemas

from services.pdf_parser import extract_text_from_pdf
from services.ai_service import analyze_resume

UPLOAD_FOLDER = "uploads"


def process_resume(file, db):

    # Create uploads folder if it doesn't exist
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # Generate unique filename
    unique_filename = f"{uuid.uuid4()}.pdf"

    # Full file path
    file_path = os.path.join(UPLOAD_FOLDER, unique_filename)

    # Save uploaded PDF
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Save resume metadata in database
    resume = crud.create_resume(
        db,
        schemas.ResumeCreate(
            user_id=1,   # Temporary for MVP
            resume_title=os.path.splitext(file.filename)[0],
            file_name=file.filename,
            file_url=f"uploads/{unique_filename}",
            is_active=True
        )
    )

    # Extract text from PDF
    text = extract_text_from_pdf(file_path)

    # Analyze resume using AI
    analysis = analyze_resume(text)

    # Save AI analysis
    crud.create_resume_analysis(
        db,
        schemas.ResumeAnalysisCreate(
            resume_id=resume.resume_id,
            score=analysis["score"],
            strengths="\n".join(analysis["strengths"]),
            weaknesses="\n".join(analysis["weaknesses"]),
            missing_skills="\n".join(analysis["missing_skills"]),
            career_suggestions="\n".join(analysis["career_suggestions"])
        )
    )

    # Return response
    return {
        "message": "Resume processed successfully",
        "resume_id": resume.resume_id,
        "analysis": analysis
    }