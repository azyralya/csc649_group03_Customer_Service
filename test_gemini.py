
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("ERROR: Gemini API key not found.")
else:
    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents="Reply with: StyleAssist Gemini connection successful!"
        )

        print("SUCCESS: Gemini API connection works!")
        print("Gemini response:", response.text)

    except Exception as e:
        print("Gemini connection failed.")
        print("Error type:", type(e).__name__)
        print("Error details:", str(e))