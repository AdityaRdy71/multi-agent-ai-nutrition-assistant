def generate_meal_plan(calories: float, diet_type: str) -> dict:
    if diet_type == "vegetarian":
        return {
            "calories": calories,
            "breakfast": "Oats with milk and banana",
            "lunch": "2 chapati, dal, and salad",
            "dinner": "Paneer salad with vegetables",
            "snacks": "Sprouts chaat"
        }
    else:
        return {
            "calories": calories,
            "breakfast": "Boiled eggs with toast",
            "lunch": "Grilled chicken with rice and vegetables",
            "dinner": "Fish curry with salad",
            "snacks": "Greek yogurt with nuts"
        }
        