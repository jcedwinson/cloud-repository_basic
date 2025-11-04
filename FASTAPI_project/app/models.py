from sqlalchemy import Column, Integer, String, Boolean
from .database import Base

class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    subject = Column(String(50), nullable=False)
    experience = Column(Integer, nullable=False)
    gender = Column(String(10))
    is_active = Column(Boolean, default=True)
