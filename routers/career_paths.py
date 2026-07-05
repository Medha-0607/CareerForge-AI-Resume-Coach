

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud
import schemas
from database import SessionLocal

router = APIRouter(prefix="/career-paths", tags=["Career Paths"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[schemas.CareerPathResponse])
def read_career_paths(db: Session = Depends(get_db)):
    return crud.get_career_paths(db)


@router.post("/", response_model=schemas.CareerPathResponse)
def create_career_path(
    career_path: schemas.CareerPathCreate,
    db: Session = Depends(get_db)
):
    return crud.create_career_path(db, career_path)