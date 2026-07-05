from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud
import schemas
from database import SessionLocal

router = APIRouter(
    prefix="/resume-versions",
    tags=["Resumes"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[schemas.ResumeResponse])
def read_resumes(db: Session = Depends(get_db)):
    return crud.get_resumes(db)


@router.post("/", response_model=schemas.ResumeResponse)
def create_resume(resume: schemas.ResumeCreate,
                  db: Session = Depends(get_db)):
    return crud.create_resume(db, resume)