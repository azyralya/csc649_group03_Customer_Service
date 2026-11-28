# StyleAssist Backend

This folder contains the Python backend for StyleAssist,
an AI-powered customer service chatbot for StyleHub,
a fictional fashion retail store.

## Technologies

- Python
- Google Gemini API
- Pandas
- Scikit-learn
- Python-dotenv
- CSV dataset
- TF-IDF vectorization
- Cosine similarity

## Implemented Backend Features

1. Load the fashion retail FAQ dataset from CSV.
2. Receive customer questions from the Streamlit frontend.
3. Validate customer input.
4. Identify relevant FAQ answers using TF-IDF and cosine similarity.
5. Return the matching FAQ answer when the similarity score meets the threshold of 0.25.
6. Generate an AI response using Google Gemini when no suitable FAQ match is found.
7. Return the chatbot response to the frontend.
8. Handle invalid input and Gemini API errors.

## Python Files

### chatbot_backend.py

Manages the main chatbot response logic and coordinates
FAQ retrieval and Gemini response generation.

### faq_retrieval.py

Loads the custom FAQ dataset and retrieves relevant answers
using TF-IDF vectorization and cosine similarity.

### gemini_backend.py

Manages Google Gemini API integration, prompt instructions,
AI response generation and API error handling.

## Backend Workflow

1. The customer submits a question through the Streamlit interface.
2. The backend validates the question.
3. The FAQ retrieval component calculates the similarity score.
4. If a suitable FAQ match is found, the corresponding answer is returned.
5. Otherwise, the question is sent to Google Gemini.
6. The response is returned to the Streamlit frontend.

## Environment Configuration

The Gemini API requires a valid GEMINI_API_KEY configured
in the local .env file.

The actual API key must not be committed to GitHub.
Refer to the root README.md and .env.example for setup instructions.

## Responsible Member

Nurul Saiyidah binti Mohd Rohim

GitHub username: saiyidahrohim

Role: Backend Developer / Model Integrator

## Status

Backend development has been completed and integrated
with the Streamlit frontend. Initial FAQ retrieval and Gemini
response generation have been tested.

Further chatbot evaluation using the prepared test cases
and Python testing script is pending.
