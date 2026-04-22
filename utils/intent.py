def detect_intent(query):
    query = query.lower()

    if any(word in query for word in ["hello", "hi", "hey"]):
        return "greeting"

    if any(word in query for word in ["price", "cost", "plan"]):
        return "pricing"

    if any(word in query for word in ["buy", "purchase", "subscribe"]):
        return "high_intent"

    return "general"