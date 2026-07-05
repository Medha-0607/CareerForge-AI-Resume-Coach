from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from services.resume_service import process_resume
from sqlalchemy.orm import Session
from database import SessionLocal

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
async def upload_resume(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    result = process_resume(file, db)

    return result
