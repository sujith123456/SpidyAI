from app.intent.classifier import classify

from app.skills.apps import open_app
from app.memory.memory import remember, recall
from app.brain.gemini import ask_gemini


def process_command(command):

    result = classify(command)

    intent = result["intent"]

    if intent == "OPEN_APP":
        return open_app(result["app"])

    elif intent == "STORE_MEMORY":
        return remember(
            result["key"],
            result["value"]
        )

    elif intent == "RECALL_MEMORY":
        return recall(result["key"])

    elif intent == "EXIT":
        return "Goodbye Partner."

    else:
        return ask_gemini(command)