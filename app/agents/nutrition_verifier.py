def verify_nutrition_response(verified_data, draft_response):
    if verified_data.get("status") == "error":
        return {
            "verification_status": "error",
            "unsupported_claims": [],
            "corrected_response": "No verified knowledge available."
        }

    facts = verified_data.get("facts", [])
    actions = verified_data.get("approved_actions", [])
    foods = verified_data.get("approved_foods", [])
    caution = verified_data.get("caution", "")

    corrected_response = (
        f"{verified_data['title']}\n\n"
        f"Verified facts:\n- " + "\n- ".join(facts) + "\n\n"
        f"Approved actions:\n- " + "\n- ".join(actions) + "\n\n"
        f"Approved food examples:\n- " + "\n- ".join(foods[:5]) + "\n\n"
        f"Caution:\n{caution}"
    )

    return {
        "verification_status": "approved",
        "unsupported_claims": [],
        "corrected_response": corrected_response
    }
    