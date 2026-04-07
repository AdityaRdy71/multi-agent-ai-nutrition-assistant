def swap_meal(meal_type: str, diet_type: str) -> str:
    vegetarian_swaps = {
        "breakfast": "Vegetable upma with peanuts",
        "lunch": "Brown rice, rajma, and cucumber salad",
        "dinner": "Tofu stir-fry with vegetables",
        "snacks": "Roasted chana and fruit"
    }

    non_vegetarian_swaps = {
        "breakfast": "Omelette with whole wheat toast",
        "lunch": "Grilled chicken with brown rice",
        "dinner": "Egg curry with sautéed vegetables",
        "snacks": "Boiled eggs and nuts"
    }

    if diet_type == "vegetarian":
        return vegetarian_swaps.get(meal_type, "No swap available")
    else:
        return non_vegetarian_swaps.get(meal_type, "No swap available")
        