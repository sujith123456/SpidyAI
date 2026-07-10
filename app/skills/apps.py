import subprocess
from app.config.apps import APPS


def open_app(app_name):
    """
    Opens any application listed in the APPS dictionary.
    """

    app_name = app_name.lower()

    if app_name not in APPS:
        return f"Sorry, I don't know how to open {app_name}."

    try:
        subprocess.Popen(APPS[app_name])
        return f"Opening {app_name.title()}."

    except Exception as e:
        print(e)
        return f"Sorry, I couldn't open {app_name}."