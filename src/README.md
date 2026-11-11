
# StyleAssist Backend

This folder contains the Python backend for StyleAssist,
an AI-powered customer service chatbot for StyleHub,
a fictional fashion retail store.

## Technologies

- Python
- Google Gemini API (planned)
- CSV dataset
- Text similarity retrieval

## Planned Backend Features

1. Load the fashion retail FAQ dataset from CSV.
2. Receive customer questions from the Streamlit frontend.
3. Find relevant question-answer pairs from the dataset.
4. Prepare a prompt using the retrieved information.
5. Send the prompt to the Gemini AI model.
6. Return the generated answer to the frontend.
7. Handle unsupported questions and API errors.

## Planned Python Files

- chatbot.py
  Main chatbot response logic.

- retrieval.py
  Dataset loading and question matching.

- llm.py
  Gemini API integration.

## Responsible Member

Saiyidah - Backend Developer / Model Integrator

## Status

Backend development is in progress.
