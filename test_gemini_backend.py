
from src.gemini_backend import get_gemini_response

# Test customer question
question = "What should I wear for a casual dinner?"

print("Testing StyleAssist Gemini Backend...")
print("Customer:", question)

# Get Gemini response
answer = get_gemini_response(question)

print("\nStyleAssist:")
print(answer)