from app.config.apps import APPS
from app.intent.patterns import INTENTS


TIME_PATTERNS = [
    "what time is it",
    "what's the time",
    "what is the time",
    "tell me the time",
    "time now",
    "the time now",
    "current time"
]
def detect(command):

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
    if command in ["exit", "quit", "goodbye", "bye"]:
        return {
            "intent": "EXIT"
        }
    for intent, patterns in INTENTS.items():

        if command in patterns:

            return {
                "intent": intent
            }

    # Default
    return {
        "intent": "ASK_AI"
    }