def get_progress_insight(hunger_level: str, energy_level: str, adherence_score: int) -> str:
    if hunger_level == "high":
        return "You seem very hungry. Try adding a better protein or fiber snack."

    if energy_level == "low":
        return "Your energy seems low. Your meals may need better balance and timing."

    if adherence_score < 5:
        return "Your adherence is low. Try a simpler diet plan with easier meals."

    return "You are doing well. Keep following the plan consistently."
    