import os
import json

from groq import Groq
from dotenv import load_dotenv
from fastapi import HTTPException


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def analyze_resume(resume_text):

    try:

        prompt = f"""
 You are an expert ATS Resume Reviewer.

Analyze the following resume.

Return ONLY valid JSON.

Rules:
- Score must be an integer between 0 and 100.
- Never use a 1–10 scale.
- Do not include markdown.
- Do not include explanations.
- Return only JSON.
- The values below are examples only.

Format:

{{
    "score": 85,
    "strengths": [],
    "weaknesses": [],
    "missing_skills": [],
    "career_suggestions": []
}}

Resume:

{resume_text}
        
        """

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        content = response.choices[0].message.content.strip()

        if content.startswith("```json"):
            content = content.replace("```json", "", 1)

        if content.endswith("```"):
            content = content[:-3]

        content = content.strip()

        return json.loads(content)

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"AI analysis failed: {str(e)}"
        )