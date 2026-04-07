from sqlalchemy import Column, Integer, String, Float
from app.db.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    weight = Column(Float, nullable=False)
    height = Column(Float, nullable=False)
    goal = Column(String, nullable=False)
    diet_type = Column(String, nullable=False)

class DietPlan(Base):
    __tablename__ = "diet_plans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    calories = Column(Float, nullable=False)
    breakfast = Column(String, nullable=False)
    lunch = Column(String, nullable=False)
    dinner = Column(String, nullable=False)
    snacks = Column(String, nullable=False)

class ProgressLog(Base):
    __tablename__ = "progress_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    weight = Column(Float, nullable=False)
    hunger_level = Column(String, nullable=False)
    energy_level = Column(String, nullable=False)
    adherence_score = Column(Integer, nullable=False)
    
