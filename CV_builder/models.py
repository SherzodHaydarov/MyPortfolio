from pydantic import BaseModel, EmailStr
from typing import List, Optional

class Education(BaseModel):
    institution: str
    degree: str
    year: str

class Experience(BaseModel):
    company: str
    position: str
    duration: str
    description: str

class CVModel(BaseModel):
    full_name: str
    job_title: str  # Masalan: Senior Backend Developer
    email: EmailStr
    phone: str
    linkedin: Optional[str]
    github: Optional[str]
    summary: str    # O'zi haqida qisqacha ma'lumot
    skills: List[str]
    education: List[Education]
    work_experience: List[Experience]
    languages: List[str]