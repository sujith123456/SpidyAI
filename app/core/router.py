from app.skills.apps import open_app
from app.config.apps import APPS
from app.brain.gemini import ask_gemini
from app.memory.memory import remember, recall


def process_command(command):

    command = command.lower().strip()

    # ---------- OPEN APPS ----------
    for app_name in APPS:

        if "open" in command and app_name in command:

            return open_app(app_name)

    # ---------- REMEMBER ----------
    if command.startswith("remember my"):

        text = command.replace("remember my", "").strip()

        if " is " in text:

            key, value = text.split(" is ", 1)

            return remember(key.strip(), value.strip())

    # ---------- RECALL ----------
    if command.startswith("what is my"):

        key = command.replace("what is my", "").strip()

        return recall(key)

    # ---------- AI ----------
    return ask_gemini(command)