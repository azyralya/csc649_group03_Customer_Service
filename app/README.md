# StyleAssist Frontend

This folder contains the frontend application for
StyleAssist, an AI-powered fashion retail customer
service chatbot developed for StyleHub, a fictional
online fashion retailer.

## Technologies Used

- Python
- Streamlit
- Streamlit Session State

## Implemented Features

1. Chatbot welcome message.
2. Customer question input using a chat interface.
3. Customer and chatbot message display.
4. Conversation history using Streamlit Session State.
5. Integration with the Python chatbot backend.
6. Popular suggested questions with automatic submission.
7. Clear Chat functionality.
8. Automatic restoration of the welcome message
   after clearing the chat.
9. Loading spinner while processing customer questions.
10. Sidebar containing chatbot information and guidance.
11. User-friendly interface with a Pastel Baby Blue theme.

## File Structure

| File | Description |
|---|---|
| `main.py` | Main Streamlit application containing the chatbot interface and backend integration. |
| `README.md` | Frontend documentation. |

## Frontend Workflow

1. The customer opens the StyleAssist chatbot.
2. The application displays a welcome message and
   popular suggested questions.
3. The customer enters a question or selects a
   suggested question.
4. The question is passed to the chatbot backend.
5. A loading spinner is displayed while the backend
   processes the question.
6. The chatbot response is displayed in the chat interface.
7. The conversation is stored using Streamlit Session State.
8. The customer can clear the conversation and start again.

## Backend Integration

The Streamlit frontend connects to the Python backend
through the `get_chatbot_response()` function from
`src/chatbot_backend.py`.

The backend processes customer questions using FAQ
retrieval and Google Gemini API integration.

The frontend displays the response returned by the
backend without performing the FAQ retrieval or
AI response generation itself.

## How to Run

Open a terminal in the root project directory.

Ensure that the required packages are installed and
the local `.env` file contains a configured Gemini API key.

Run the following command:

```bash
python -m streamlit run app/main.py
```

The chatbot can be accessed through the local URL
displayed in the terminal.

## User Interface and Testing Evidence

The StyleAssist interface and sample chatbot interactions
are documented in the
[System Testing Report](../docs/SYSTEM_TESTING_REPORT.md).

The initial frontend functional testing covered:

- FAQ question responses.
- Fashion recommendation responses.
- Popular question submission.
- Repeated question selection.
- Welcome message restoration.
- Clear Chat functionality.
- Chat interaction after clearing the conversation.
- Frontend interface and sidebar display.

All eight recorded functional tests passed.

## Limitations

- The application requires a working Python environment
  and the necessary dependencies.
- Gemini-generated responses depend on API availability,
  internet connectivity and valid API configuration.
- Streamlit Session State maintains the displayed
  conversation history, but this does not guarantee
  that the backend understands previous conversation turns.
- Further chatbot response evaluation is pending.

## Responsible Member

- Name: Siti Khadijah binti Mohd Pariff
- GitHub username: khadijahpariff
- Role: Frontend Developer

## Status

Frontend development and backend integration have
been completed.

Initial frontend functional testing has been conducted
successfully. Further chatbot evaluation is pending.
