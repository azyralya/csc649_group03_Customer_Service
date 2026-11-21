
from src.chatbot_backend import get_chatbot_response

# Test 1: Question expected to match the FAQ dataset
faq_question = "How long does delivery take?"

print("=" * 50)
print("TEST 1: FAQ RETRIEVAL")
print("=" * 50)

faq_answer = get_chatbot_response(faq_question)

print("Customer:", faq_question)
print("StyleAssist:", faq_answer)


# Test 2: Question expected to use Gemini
gemini_question = (
    "What outfit would you recommend "
    "for a beach holiday?"
)

print("\n" + "=" * 50)
print("TEST 2: GEMINI FALLBACK")
print("=" * 50)

gemini_answer = get_chatbot_response(gemini_question)

print("Customer:", gemini_question)
print("StyleAssist:", gemini_answer)