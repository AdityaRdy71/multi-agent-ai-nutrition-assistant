def verify_knowledge_response(knowledge_item: dict) -> dict:
    if not knowledge_item:
        return {
            "status": "error",
            "message": "No verified knowledge found for this topic."
        }

    required_keys = [
        "title",
        "summary",
        "facts",
        "approved_actions",
        "approved_foods",
        "caution"
    ]

    for key in required_keys:
        if key not in knowledge_item:
            return {
                "status": "error",
                "message": f"Missing required field: {key}"
            }

    return {
        "status": "success",
        "verified_response": {
            "title": knowledge_item["title"],
            "summary": knowledge_item["summary"],
            "facts": knowledge_item["facts"],
            "approved_actions": knowledge_item["approved_actions"],
            "approved_foods": knowledge_item["approved_foods"],
            "caution": knowledge_item["caution"],
            "evidence": knowledge_item.get("evidence", []),
            "confidence_level": knowledge_item.get("confidence_level", "medium")
        }
    }
    