from google import genai
from dotenv import load_dotenv
import os

# Load the .env file
load_dotenv()

# Read the API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Create the Gemini client
client = genai.Client(api_key=API_KEY)

def ask_gemini(question):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=question
    )

    return response.text