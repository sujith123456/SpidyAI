from app.skills.apps import open_app
from app.config.apps import APPS
from app.brain.gemini import ask_gemini


def process_command(command):

    command = command.lower().strip()

    for app_name in APPS:
        if "open" in command and app_name in command:
            return open_app(app_name)

    return ask_gemini(command)