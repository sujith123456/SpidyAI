from app.brain.gemini import ask_gemini

question = "Who are you?"

answer = ask_gemini(question)

print(answer)