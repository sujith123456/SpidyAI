from app.speech.listener import listen
from app.speech.speaker import speak
from app.core.router import process_command


class Spidy:

    def run(self):

        speak("Hello Partner! Spidy is online.")

        while True:

            text = listen()

            if not text:
                continue

            

            answer = process_command(text)
            speak(answer)
            if answer == "Goodbye Partner.":
                 break

            