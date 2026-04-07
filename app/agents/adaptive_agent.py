def get_adaptive_suggestion(hunger_level: str, energy_level: str, adherence_score: int) -> str:
    if hunger_level == "high":
        return "Add a protein-rich evening snack like sprouts, yogurt, or boiled eggs."

    if energy_level == "low":
        return "Improve meal timing and include more balanced meals with protein and complex carbs."

    if adherence_score < 5:
        return "Simplify the diet plan with easier meals that are faster to prepare."

    return "Continue the same plan for now and monitor progress for a few more days."
    