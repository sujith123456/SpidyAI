from app.speech.listener import listen
from app.speech.speaker import speak
from app.core.router import process_command


class Spidy:

    def run(self):

        speak("Hello! I am Spidy. How can I help you?")

        text = listen()

        if not text:
            speak("Sorry, I couldn't hear you.")
            return

        answer = process_command(text)

        speak(answer)