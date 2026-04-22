def detect_intent(user_input):
    text = user_input.lower()

    # High intent FIRST
    if any(word in text for word in ["buy", "subscribe", "try", "start", "want", "sign up"]):
        return "high_intent"

    # Pricing / product queries
    elif any(word in text for word in ["price", "plan", "cost", "pricing", "pro", "basic"]):
        return "pricing"

    # Greeting
    elif any(word in text for word in ["hi", "hello", "hey"]):
        return "greeting"

    return "unknown"