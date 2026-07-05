from pydantic import BaseModel
from typing import Optional
from datetime import date


class UserCreate(BaseModel):
    first_name: str
    last_name: Optional[str] = None
    email: str
    password_hash: str
    phone: Optional[str] = None


class UserResponse(BaseModel):
    user_id: int
    first_name: str
    last_name: Optional[str] = None
    email: str
    phone: Optional[str] = None

    class Config:
        from_attributes = True



class CareerPathCreate(BaseModel):
    title: str
    description: str | None = None


class CareerPathResponse(BaseModel):
    career_path_id: int
    title: str
    description: str | None = None

    class Config:
        from_attributes = True


class SkillCreate(BaseModel):
    skill_name: str
    category: str | None = None


class SkillResponse(BaseModel):
    skill_id: int
    skill_name: str
    category: str | None = None

    class Config:
        from_attributes = True


class ResumeCreate(BaseModel):
    user_id: int
    resume_title: str
    file_name: str
    file_url: str
    is_active: bool = True


class ResumeResponse(BaseModel):
    resume_id: int
    user_id: int
    resume_title: str
    file_name: str
    file_url: str
    is_active: bool

    class Config:
        from_attributes = True



class ResumeVersionCreate(BaseModel):

    resume_id: int
    version_number: int
    file_name: str
    file_url: str


class ResumeVersionResponse(ResumeVersionCreate):

    version_id: int

    class Config:
        from_attributes = True





class SkillCreate(BaseModel):

    skill_name: str

    category: str


class SkillResponse(SkillCreate):

    skill_id: int

    class Config:
        from_attributes=True





class ResumeSkillCreate(BaseModel):

    version_id:int

    skill_id:int

    confidence_score:float

    extracted_by_ai:bool


class ResumeSkillResponse(ResumeSkillCreate):

    resume_skill_id:int

    class Config:

        from_attributes=True






class UserGoalCreate(BaseModel):

    user_id: int
    career_path_id: int
    target_date: date


class UserGoalResponse(BaseModel):

    user_goal_id: int
    user_id: int
    career_path_id: int
    target_date: date

    class Config:
        from_attributes = True



class ResumeAnalysisCreate(BaseModel):

    resume_id: int

    score: int

    strengths: str

    weaknesses: str

    missing_skills: str

    career_suggestions: str


class ResumeAnalysisResponse(ResumeAnalysisCreate):

    analysis_id: int

    class Config:

        from_attributes = True