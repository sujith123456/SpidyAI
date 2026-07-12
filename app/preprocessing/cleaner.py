import re



WAKE_WORDS = [
    "hey spidey",
    "spidey",
]


FILLER_WORDS = [
    "please",
    "could you",
    "can you",
    "would you",
    "for me",
    "kindly",
    "tell me",
    "give me",
    "show me",
    "i want to",
    "i need to",
    "would you please",
    "can you please",
]


def clean(command):

    command = command.lower().strip()

    for word in WAKE_WORDS:
        command = command.replace(word, "")
    for word in FILLER_WORDS:
        command = command.replace(word, "")   

    command = re.sub(r"[^\w\s]", "", command)

    command = " ".join(command.split())
    return command