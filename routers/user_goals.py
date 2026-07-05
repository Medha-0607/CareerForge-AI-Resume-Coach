from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud
import schemas
from database import SessionLocal

router = APIRouter(
    prefix="/user-goals",
    tags=["User Goals"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get(
    "/",
    response_model=list[schemas.UserGoalResponse]
)
def read_user_goals(
        db: Session = Depends(get_db)
):
    return crud.get_user_goals(db)


@router.post(
    "/",
    response_model=schemas.UserGoalResponse
)
def create_user_goal(
        goal: schemas.UserGoalCreate,
        db: Session = Depends(get_db)
):
    return crud.create_user_goal(db, goal)