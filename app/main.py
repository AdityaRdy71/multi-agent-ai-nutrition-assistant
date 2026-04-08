from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.db.database import engine, Base, SessionLocal
from app.db import models, schemas, crud
from app.agents.calorie_agent import calculate_calories
from app.agents.meal_planner_agent import generate_meal_plan
from app.agents.swap_agent import swap_meal
from app.agents.progress_agent import get_progress_insight
from app.agents.verified_response_agent import build_verified_response
from app.agents.nutrition_verifier import verify_nutrition_response
from app.knowledge.pipeline import get_verified_knowledge

app = FastAPI()

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_user_progress(user_id: int):
    db = SessionLocal()
    try:
        return (
            db.query(models.ProgressLog)
            .filter(models.ProgressLog.user_id == user_id)
            .all()
        )
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Dietician AI API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/users", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db=db, user=user)


@app.get("/users", response_model=list[schemas.UserResponse])
def get_users(db: Session = Depends(get_db)):
    return crud.get_users(db=db)


@app.post("/diet-plans", response_model=schemas.DietPlanResponse)
def create_diet_plan(plan: schemas.DietPlanCreate, db: Session = Depends(get_db)):
    return crud.create_diet_plan(db=db, plan=plan)


@app.get("/diet-plans", response_model=list[schemas.DietPlanResponse])
def get_diet_plans(db: Session = Depends(get_db)):
    return crud.get_diet_plans(db=db)


@app.get("/calculate-calories")
def get_calories(weight: float, height: float, age: int, goal: str):
    calories = calculate_calories(weight=weight, height=height, age=age, goal=goal)
    return {
        "weight": weight,
        "height": height,
        "age": age,
        "goal": goal,
        "calories": calories
    }


@app.get("/generate-meal-plan")
def get_meal_plan(calories: float, diet_type: str):
    plan = generate_meal_plan(calories=calories, diet_type=diet_type)
    return plan


@app.get("/auto-generate-plan")
def auto_generate_plan(
    user_id: int,
    weight: float,
    height: float,
    age: int,
    goal: str,
    diet_type: str,
    db: Session = Depends(get_db)
):
    calories = calculate_calories(weight=weight, height=height, age=age, goal=goal)
    plan = generate_meal_plan(calories=calories, diet_type=diet_type)

    diet_plan_data = schemas.DietPlanCreate(
        user_id=user_id,
        calories=plan["calories"],
        breakfast=plan["breakfast"],
        lunch=plan["lunch"],
        dinner=plan["dinner"],
        snacks=plan["snacks"]
    )

    saved_plan = crud.create_diet_plan(db=db, plan=diet_plan_data)

    return {
        "message": "Diet plan generated and saved successfully",
        "calories": calories,
        "meal_plan": saved_plan
    }


@app.get("/swap-meal")
def get_swapped_meal(meal_type: str, diet_type: str):
    new_meal = swap_meal(meal_type=meal_type, diet_type=diet_type)
    return {
        "meal_type": meal_type,
        "diet_type": diet_type,
        "new_meal": new_meal
    }


@app.post("/progress", response_model=schemas.ProgressLogResponse)
def create_progress_log(progress: schemas.ProgressLogCreate, db: Session = Depends(get_db)):
    return crud.create_progress_log(db=db, progress=progress)


@app.get("/progress", response_model=list[schemas.ProgressLogResponse])
def get_progress_logs(db: Session = Depends(get_db)):
    return crud.get_progress_logs(db=db)


@app.get("/progress-insight")
def progress_insight(hunger_level: str, energy_level: str, adherence_score: int):
    insight = get_progress_insight(
        hunger_level=hunger_level,
        energy_level=energy_level,
        adherence_score=adherence_score
    )
    return {
        "hunger_level": hunger_level,
        "energy_level": energy_level,
        "adherence_score": adherence_score,
        "insight": insight
    }


@app.get("/latest-progress-insight")
def latest_progress_insight(user_id: int, db: Session = Depends(get_db)):
    latest_log = crud.get_latest_progress_log(db=db, user_id=user_id)

    if not latest_log:
        return {"message": "No progress logs found for this user"}

    insight = get_progress_insight(
        hunger_level=latest_log.hunger_level,
        energy_level=latest_log.energy_level,
        adherence_score=latest_log.adherence_score
    )

    return {
        "user_id": user_id,
        "latest_progress": {
            "weight": latest_log.weight,
            "hunger_level": latest_log.hunger_level,
            "energy_level": latest_log.energy_level,
            "adherence_score": latest_log.adherence_score
        },
        "insight": insight
    }


@app.get("/adaptive-suggestion")
def adaptive_suggestion(user_id: int):
    try:
        progress_entries = get_user_progress(user_id)

        if not progress_entries:
            return {"message": "No progress data found."}

        latest_progress = progress_entries[-1]

        hunger_level = (
            latest_progress["hunger_level"]
            if isinstance(latest_progress, dict)
            else latest_progress.hunger_level
        )
        energy_level = (
            latest_progress["energy_level"]
            if isinstance(latest_progress, dict)
            else latest_progress.energy_level
        )
        weight = (
            latest_progress["weight"]
            if isinstance(latest_progress, dict)
            else latest_progress.weight
        )
        adherence_score = (
            latest_progress["adherence_score"]
            if isinstance(latest_progress, dict)
            else latest_progress.adherence_score
        )

        if hunger_level == "high":
            topic_key = "high_hunger"
        elif energy_level == "low":
            topic_key = "low_energy"
        else:
            topic_key = "fat_loss"

        verified = build_verified_response(topic_key)

        verification = verify_nutrition_response(
            verified_data=verified,
            draft_response="Generate verified adaptive nutrition suggestion."
        )

        adaptive_text = (
            verification.get("corrected_response", str(verification))
            if isinstance(verification, dict)
            else verification
        )

        return {
            "latest_progress": {
                "weight": weight,
                "hunger_level": hunger_level,
                "energy_level": energy_level,
                "adherence_score": adherence_score
            },
            "topic_used": topic_key,
            "adaptive_suggestion": adaptive_text
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


@app.get("/demo-plan")
def demo_plan(weight: float, height: float, age: int, goal: str, diet_type: str):
    calories = calculate_calories(
        weight=weight,
        height=height,
        age=age,
        goal=goal
    )

    meal_plan = generate_meal_plan(
        calories=calories,
        diet_type=diet_type
    )

    return {
        "message": "Prototype diet plan generated successfully",
        "profile": {
            "weight": weight,
            "height": height,
            "age": age,
            "goal": goal,
            "diet_type": diet_type
        },
        "recommended_calories": calories,
        "meal_plan": meal_plan
    }


@app.get("/demo-progress")
def demo_progress(user_id: int, db: Session = Depends(get_db)):
    try:
        latest_log = crud.get_latest_progress_log(db=db, user_id=user_id)

        if not latest_log:
            return {"message": "No progress logs found for this user"}

        insight = get_progress_insight(
            hunger_level=latest_log.hunger_level,
            energy_level=latest_log.energy_level,
            adherence_score=latest_log.adherence_score
        )

        if latest_log.hunger_level == "high":
            topic_key = "high_hunger"
        elif latest_log.energy_level == "low":
            topic_key = "low_energy"
        else:
            topic_key = "fat_loss"

        verified = build_verified_response(topic_key)

        verification = verify_nutrition_response(
            verified_data=verified,
            draft_response="Generate verified adaptive nutrition suggestion."
        )

        adaptive_text = (
            verification.get("corrected_response", str(verification))
            if isinstance(verification, dict)
            else verification
        )

        return {
            "message": "Progress review generated successfully",
            "user_id": user_id,
            "latest_progress": {
                "weight": latest_log.weight,
                "hunger_level": latest_log.hunger_level,
                "energy_level": latest_log.energy_level,
                "adherence_score": latest_log.adherence_score
            },
            "progress_insight": insight,
            "topic_used": topic_key,
            "adaptive_suggestion": adaptive_text
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }



@app.get("/verified-knowledge-response")
def verified_knowledge_response(topic_key: str):
    try:
        verified = build_verified_response(topic_key)

        if verified["status"] == "error":
            return verified

        draft_response = f"""
Topic: {verified['title']}

Verified facts:
{chr(10).join(verified['facts'])}

Approved actions:
{chr(10).join(verified['approved_actions'])}

Approved foods:
{', '.join(verified['approved_foods'])}

Caution:
{verified['caution']}
"""

        final_response = verify_nutrition_response(
            verified_data=verified,
            draft_response=draft_response
        )

        return {
            "topic_key": topic_key,
            "verified_data": verified,
            "final_verified_response": final_response
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@app.get("/knowledge/{topic_key}")
def knowledge_response(topic_key: str):
    return get_verified_knowledge(topic_key)
    