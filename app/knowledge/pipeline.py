from app.knowledge.retriever import get_knowledge
from app.knowledge.verifier import verify_knowledge_response


def get_verified_knowledge(topic_key: str) -> dict:
    knowledge_item = get_knowledge(topic_key)
    return verify_knowledge_response(knowledge_item)
    