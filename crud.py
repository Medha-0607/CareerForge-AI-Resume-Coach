from sqlalchemy.orm import Session
import models
import schemas

def get_users(db: Session):
    return db.query(models.User).all()


def create_user(db: Session, user: schemas.UserCreate):

    db_user = models.User(
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        password_hash=user.password_hash,
        phone=user.phone
    )

    db.add(db_user)

    db.commit()

    db.refresh(db_user)

    return db_user



def create_user(db: Session, user: schemas.UserCreate):

    db_user = models.User(
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        password_hash=user.password_hash,
        phone=user.phone
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

def create_career_path(
    db: Session,
    career_path: schemas.CareerPathCreate
):

    db_career = models.CareerPath(
        title=career_path.title,
        description=career_path.description
    )

    db.add(db_career)
    db.commit()
    db.refresh(db_career)

    return db_career


def get_skills(db: Session):
    return db.query(models.Skill).all()


def create_skill(db: Session, skill: schemas.SkillCreate):

    db_skill = models.Skill(
        skill_name=skill.skill_name,
        category=skill.category
    )

    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)

    return db_skill



def get_resumes(db: Session):
    return db.query(models.Resume).all()


def create_resume(db: Session, resume: schemas.ResumeCreate):

    db_resume = models.Resume(**resume.model_dump())

    db.add(db_resume)

    db.commit()

    db.refresh(db_resume)

    return db_resume



def get_resume_versions(db: Session):

    return db.query(models.ResumeVersion).all()


def create_resume_version(db: Session,
                          version: schemas.ResumeVersionCreate):

    db_version = models.ResumeVersion(**version.model_dump())

    db.add(db_version)

    db.commit()

    db.refresh(db_version)

    return db_version





def get_skills(db: Session):

    return db.query(models.Skill).all()


def create_skill(db: Session,
                 skill: schemas.SkillCreate):

    db_skill=models.Skill(**skill.model_dump())

    db.add(db_skill)

    db.commit()

    db.refresh(db_skill)

    return db_skill







def get_resume_skills(db:Session):

    return db.query(models.ResumeSkill).all()


def create_resume_skill(db:Session,
                        rs:schemas.ResumeSkillCreate):

    db_rs=models.ResumeSkill(**rs.model_dump())

    db.add(db_rs)

    db.commit()

    db.refresh(db_rs)

    return db_rs






def get_user_goals(db: Session):

    return db.query(models.UserGoal).all()


def create_user_goal(
        db: Session,
        goal: schemas.UserGoalCreate
):

    db_goal = models.UserGoal(
        user_id=goal.user_id,
        career_path_id=goal.career_path_id,
        target_date=goal.target_date
    )

    db.add(db_goal)

    db.commit()

    db.refresh(db_goal)

    return db_goal




def create_resume_analysis(db: Session, analysis):

    db_analysis = models.ResumeAnalysis(

        resume_id=analysis.resume_id,

        score=analysis.score,

        strengths=analysis.strengths,

        weaknesses=analysis.weaknesses,

        missing_skills=analysis.missing_skills,

        career_suggestions=analysis.career_suggestions

    )

    db.add(db_analysis)

    db.commit()

    db.refresh(db_analysis)

    return db_analysis




