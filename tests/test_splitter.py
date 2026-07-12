from app.preprocessing.splitter import split_commands

tests = [
    "open chrome and what time is it",
    "open chrome",
    "open chrome and open paint",
]

for test in tests:
    print("-" * 40)
    print("Original :", test)
    print("Commands :", split_commands(test))