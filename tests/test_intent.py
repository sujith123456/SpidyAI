from app.intent.detector import detect

tests = [
    "Open Chrome",
    "Remember my favorite language is Python",
    "What is my favorite language",
    "What time is it",
    "Time now",
    "Exit",
    "Bye",
    "Tell me a joke",
]

for test in tests:
    print("-" * 40)
    print("Input :", test)
    print("Output:", detect(test))