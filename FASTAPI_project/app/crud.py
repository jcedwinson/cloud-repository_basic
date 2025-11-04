from sqlalchemy.orm import Session
from . import models, schemas

def get_teachers(db: Session):
    return db.query(models.Teacher).all()

def get_teacher(db: Session, teacher_id: int):
    return db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()

def create_teacher(db: Session, teacher: schemas.TeacherCreate):
    db_teacher = models.Teacher(
        first_name=teacher.first_name,
        last_name=teacher.last_name,
        email=teacher.email,
        subject=teacher.subject,
        experience=teacher.experience,
        gender=teacher.gender,
        is_active=teacher.is_active
    )
    db.add(db_teacher)
    db.commit()
    db.refresh(db_teacher)
    return db_teacher

def update_teacher(db: Session, teacher_id: int, teacher_data: schemas.TeacherUpdate):
    teacher = db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()
    if not teacher:
        return None

    # Manually update fields
    if teacher_data.first_name is not None:
        teacher.first_name = teacher_data.first_name
    if teacher_data.last_name is not None:
        teacher.last_name = teacher_data.last_name
    if teacher_data.email is not None:
        teacher.email = teacher_data.email
    if teacher_data.subject is not None:
        teacher.subject = teacher_data.subject
    if teacher_data.experience is not None:
        teacher.experience = teacher_data.experience
    if teacher_data.gender is not None:
        teacher.gender = teacher_data.gender
    if teacher_data.is_active is not None:
        teacher.is_active = teacher_data.is_active

    db.commit()
    db.refresh(teacher)
    return teacher

def delete_teacher(db: Session, teacher_id: int):
    teacher = db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()
    if teacher:
        db.delete(teacher)
        db.commit()
    return teacher
