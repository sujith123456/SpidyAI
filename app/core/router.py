from app.intent.detector import detect
from datetime import datetime
from app.skills.apps import open_app
from app.memory.memory import remember, recall
from app.brain.gemini import ask_gemini
from app.preprocessing.cleaner import clean
from app.skills.registry import SKILLS
from app.preprocessing.splitter import split_commands


def process_commands(command):

    commands = split_commands(command)

    responses = []

    for cmd in commands:
        responses.append(process_command(cmd))

    return responses
def process_command(command):
    command = clean(command)
    result = detect(command)

    intent = result["intent"]

    if intent in SKILLS:

        if intent == "OPEN_APP":
            return SKILLS[intent](result["app"])

    elif intent == "STORE_MEMORY":
        return remember(
            result["key"],
            result["value"]
        )

    elif intent == "RECALL_MEMORY":
        return recall(result["key"])

    elif intent == "EXIT":
        return "Goodbye Partner."
    
    elif intent == "TIME":
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The time is {current_time}."

    else:
        return ask_gemini(command)