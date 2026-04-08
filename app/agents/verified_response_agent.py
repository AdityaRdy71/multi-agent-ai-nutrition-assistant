from app.knowledge.nutrition_knowledge import nutrition_knowledge


def build_verified_response(topic_key: str) -> dict:
    topic_data = nutrition_knowledge.get(topic_key)

    if not topic_data:
        return {
            "status": "error",
            "message": "No verified knowledge found for this topic."
        }

    return {
        "status": "success",
        "topic_key": topic_key,
        "title": topic_data["title"],
        "summary": topic_data["summary"],
        "facts": topic_data["facts"],
        "approved_actions": topic_data["approved_actions"],
        "approved_foods": topic_data["approved_foods"],
        "caution": topic_data["caution"],
        "evidence": topic_data.get("evidence", []),
        "confidence_level": topic_data.get("confidence_level", "medium")
    }
    