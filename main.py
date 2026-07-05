from fastapi import FastAPI

from routers import (
    users,
    career_paths,
    skills,
    user_goals,
    resumes,
    resume_versions,upload)
app = FastAPI()
app.include_router(users.router)
app.include_router(career_paths.router)
app.include_router(skills.router)
app.include_router(user_goals.router)
app.include_router(resumes.router)
app.include_router(resume_versions.router)

app.include_router(upload.router)