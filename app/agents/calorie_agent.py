def calculate_calories(weight: float, height: float, age: int, goal: str) -> float:
    # Simple prototype formula
    bmr = 10 * weight + 6.25 * height - 5 * age + 5

    if goal == "fat_loss":
        return bmr - 300
    elif goal == "muscle_gain":
        return bmr + 300
    else:
        return bmr
        