
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from the root .env file
load_dotenv()

# Select the Gemini model that passed our connection test
GEMINI_MODEL = "gemini-3.5-flash"


def get_gemini_response(question):
    """
    Generate a fashion customer-service response using Gemini.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "Sorry, our AI service is currently unavailable."

    try:
        client = genai.Client(api_key=api_key)

        prompt = f"""
        You are StyleAssist, a friendly fashion retail
        customer service assistant.

        Answer the customer's question politely and clearly.

        Focus on:
        - Clothing and sizing
        - Fashion recommendations
        - Delivery and shipping
        - Returns and exchanges
        - Payment and orders

        If you are unsure about store-specific policies,
        do not invent information. Explain that the
        customer should contact store support.

        Customer question: {question}
        """

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        if response.text:
            return response.text

        return "Sorry, I couldn't generate a response."

    except Exception as e:
        print("Gemini error:", type(e).__name__)
        return "Sorry, our AI service is temporarily unavailable."