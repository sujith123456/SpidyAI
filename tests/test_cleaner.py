from app.preprocessing.cleaner import clean

tests = [
    "Hey Spidey Open Chrome",
    "Hey Spidey, can you please open chrome for me",
    "I want to open paint",
    "Could you tell me the time",
    "Would you please open calculator for me",
]

for t in tests:
    print("-" * 40)
    print("Original :", t)
    print("Cleaned  :", clean(t))