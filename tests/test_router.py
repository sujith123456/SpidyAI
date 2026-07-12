from app.core.router import process_commands

tests = [
    "open chrome",
    "what time is it",
    "open chrome and what time is it",
]

for test in tests:
    print("-" * 40)
    print("Input :", test)
    print("Output:", process_commands(test))