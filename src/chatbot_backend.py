
# StyleAssist - Combined Chatbot Backend
# Developer: Saiyidah

from src.faq_retrieval import get_faq_response
from src.gemini_backend import get_gemini_response


def get_chatbot_response(question):
    """
    Answer customer questions using:
    1. Fashion FAQ dataset
    2. Gemini AI if no FAQ match is found
    """

    if not isinstance(question, str) or not question.strip():
        return "Please enter a valid question."

    # Step 1: Search the fashion FAQ dataset
    faq_answer = get_faq_response(question)

    if faq_answer:
        return faq_answer

    # Step 2: Use Gemini if no FAQ match exists
    return get_gemini_response(question)


if __name__ == "__main__":

    test_questions = [
        "How long does delivery take?",
        "What should I wear for a casual dinner?",
        "Can I return an item?"
    ]

    for question in test_questions:

        print("\nCustomer:", question)

        answer = get_chatbot_response(question)

        print("StyleAssist:", answer)