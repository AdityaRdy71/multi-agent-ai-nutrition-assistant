from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    age: int
    weight: float
    height: float
    goal: str
    diet_type: str


class UserResponse(UserCreate):
    id: int

    class Config:
        from_attributes = True

class DietPlanCreate(BaseModel):
    user_id: int
    calories: float
    breakfast: str
    lunch: str
    dinner: str
    snacks: str


class DietPlanResponse(DietPlanCreate):
    id: int

    class Config:
        from_attributes = True

class ProgressLogCreate(BaseModel):
    user_id: int
    weight: float
    hunger_level: str
    energy_level: str
    adherence_score: int


class ProgressLogResponse(ProgressLogCreate):
    id: int

    class Config:
        from_attributes = True
        
                