import json
from app.brain.gemini import ask_gemini


def classify(command):

    prompt = f"""
You are an intent classifier.

Possible intents:

OPEN_APP
STORE_MEMORY
RECALL_MEMORY
ASK_AI
EXIT

Return ONLY valid JSON.

Examples:

User: Open Chrome

Output:
{{"intent":"OPEN_APP","app":"chrome"}}

User: My favourite colour is red

Output:
{{"intent":"STORE_MEMORY","key":"favourite colour","value":"red"}}

User: What is my favourite colour?

Output:
{{"intent":"RECALL_MEMORY","key":"favourite colour"}}

User: Tell me a joke

Output:
{{"intent":"ASK_AI"}}

User: Exit

Output:
{{"intent":"EXIT"}}

Sentence:

{command}
"""

    response = ask_gemini(prompt)

    print("Gemini Response:")
    print(response)

    # Remove markdown code fences if present
    response = response.replace("```json", "")
    response = response.replace("```", "")
    response = response.strip()

    return json.loads(response)