from sqlalchemy.orm import Session
from app.db import models, schemas


def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        name=user.name,
        age=user.age,
        weight=user.weight,
        height=user.height,
        goal=user.goal,
        diet_type=user.diet_type
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_users(db: Session):
    return db.query(models.User).all()

def create_diet_plan(db: Session, plan: schemas.DietPlanCreate):
    db_plan = models.DietPlan(
        user_id=plan.user_id,
        calories=plan.calories,
        breakfast=plan.breakfast,
        lunch=plan.lunch,
        dinner=plan.dinner,
        snacks=plan.snacks
    )
    db.add(db_plan)
    db.commit()
    db.refresh(db_plan)
    return db_plan

def get_diet_plans(db: Session):
    return db.query(models.DietPlan).all()

def create_progress_log(db: Session, progress: schemas.ProgressLogCreate):
    db_progress = models.ProgressLog(
        user_id=progress.user_id,
        weight=progress.weight,
        hunger_level=progress.hunger_level,
        energy_level=progress.energy_level,
        adherence_score=progress.adherence_score
    )
    db.add(db_progress)
    db.commit()
    db.refresh(db_progress)
    return db_progress

def get_progress_logs(db: Session):
    return db.query(models.ProgressLog).all()

def get_latest_progress_log(db: Session, user_id: int):
    return (
        db.query(models.ProgressLog)
        .filter(models.ProgressLog.user_id == user_id)
        .order_by(models.ProgressLog.id.desc())
        .first()
    )
    