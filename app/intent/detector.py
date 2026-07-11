from app.config.apps import APPS


def detect_intent(command):

    command = command.lower().strip()

    # Open App
    for app in APPS:
        if "open" in command and app in command:
            return {
                "intent": "OPEN_APP",
                "app": app
            }

    # Store Memory
    if "remember my" in command:

        text = command.split("remember my", 1)[1].strip()

        if " is " in text:

            key, value = text.split(" is ", 1)

            return {
                "intent": "STORE_MEMORY",
                "key": key.strip(),
                "value": value.strip()
            }

    # Recall Memory
    if "what is my" in command:

        key = command.split("what is my", 1)[1].strip()

        return {
            "intent": "RECALL_MEMORY",
            "key": key
        }

    # Default
    return {
        "intent": "ASK_AI"
    }