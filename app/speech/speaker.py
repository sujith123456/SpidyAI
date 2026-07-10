import pyttsx3


def speak(text):
    """
    Make Spidy speak.
    """

    print(f"🗣️ Spidy: {text}")

    engine = pyttsx3.init()

    engine.setProperty("rate", 210)

    engine.say(text)

    engine.runAndWait()

    engine.stop()