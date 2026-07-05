from sqlalchemy import  Date, Numeric, Column, BigInteger, String, Text, Boolean, DateTime, Integer, ForeignKey

from sqlalchemy.sql import func
from database import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(BigInteger, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100))
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(Text, nullable=False)
    phone = Column(String(20))
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )

class CareerPath(Base):
    __tablename__ = "career_paths"

    career_path_id = Column(BigInteger, primary_key=True, index=True)
    title = Column(String(100), unique=True, nullable=False)
    description = Column(Text)


class Skill(Base):
    __tablename__ = "skills"

    skill_id = Column(BigInteger, primary_key=True, index=True)
    skill_name = Column(String(100), unique=True, nullable=False)
    category = Column(String(100))


class Resume(Base):
    __tablename__ = "resumes"

    resume_id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, ForeignKey("users.user_id"))
    resume_title = Column(String(200), nullable=False)
    file_name = Column(String(255), nullable=False)
    file_url = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())



class ResumeAnalysis(Base):
    __tablename__ = "resume_analysis"

    analysis_id = Column(BigInteger, primary_key=True, index=True)

    resume_id = Column(
        BigInteger,
        ForeignKey("resumes.resume_id"),
        nullable=False
    )

    score = Column(Integer)

    strengths = Column(Text)

    weaknesses = Column(Text)

    missing_skills = Column(Text)

    career_suggestions = Column(Text)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )



class ResumeVersion(Base):

    __tablename__ = "resume_versions"

    version_id = Column(BigInteger, primary_key=True)

    resume_id = Column(BigInteger,
                       ForeignKey("resumes.resume_id"))

    version_number = Column(Integer)

    file_name = Column(String(255))

    file_url = Column(Text)

    uploaded_at = Column(DateTime,
                         server_default=func.now())






class ResumeSkill(Base):

    __tablename__="resume_skills"

    resume_skill_id=Column(BigInteger,
                           primary_key=True)

    version_id=Column(BigInteger,
                      ForeignKey("resume_versions.version_id"))

    skill_id=Column(BigInteger,
                    ForeignKey("skills.skill_id"))

    confidence_score=Column(Numeric(5,2))

    extracted_by_ai=Column(Boolean)






class UserGoal(Base):
    __tablename__ = "user_goals"

    user_goal_id = Column(BigInteger, primary_key=True, index=True)

    user_id = Column(
        BigInteger,
        ForeignKey("users.user_id"),
        nullable=False
    )

    career_path_id = Column(
        BigInteger,
        ForeignKey("career_paths.career_path_id"),
        nullable=False
    )

    target_date = Column(Date)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )