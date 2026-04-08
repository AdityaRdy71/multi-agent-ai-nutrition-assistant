from app.knowledge.nutrition_knowledge import nutrition_knowledge

def get_knowledge(topic_key: str):
    return nutrition_knowledge.get(topic_key, None)
    