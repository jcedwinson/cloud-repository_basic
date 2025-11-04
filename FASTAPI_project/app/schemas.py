from pydantic import BaseModel
from typing import Optional

class TeacherBase(BaseModel):
    first_name: str
    last_name: str
    email: str
    subject: str
    experience: int
    gender: Optional[str] = None
    is_active: bool = True

class TeacherCreate(TeacherBase):
    pass

class TeacherUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    subject: Optional[str] = None
    experience: Optional[int] = None
    gender: Optional[str] = None
    is_active: Optional[bool] = None

class Teacher(TeacherBase):
    id: int

    class Config:
        from_attributes = True
