
# StyleAssist Project Documentation

This folder contains supporting documentation for the CSC649
StyleAssist chatbot project.

## Project Information

Project Title:
StyleAssist: AI-Powered Customer Service Chatbot for Fashion Retail

Domain:
Customer Service - Fashion Retail

Fictional Store:
StyleHub

## Documentation

### 1. System Architecture
## System Architecture

StyleAssist uses a hybrid chatbot architecture that
combines FAQ retrieval with generative AI to provide
fashion retail customer service responses.

The system consists of a Streamlit frontend, a Python
backend, a custom FAQ dataset, an FAQ retrieval module
and Google Gemini API integration.

```mermaid
flowchart TD
    A[Customer] --> B[Streamlit Frontend]
    B --> C[Python Chatbot Backend]
    C --> D[FAQ Retrieval System]
    E[Custom FAQ Dataset - 40 Q&A Pairs] --> D
    D --> F[TF-IDF and Cosine Similarity]
    F --> G{Similarity Score >= 0.25?}
    G -->|Yes| H[Return FAQ Answer]
    G -->|No| I[Google Gemini API]
    I --> J[Generate AI Response]
    H --> K[Display Response in Streamlit]
    J --> K
    K --> A
```

### Architecture Components

| Component | Description |
|---|---|
| Streamlit Frontend | Provides the chatbot interface and displays customer questions and responses. |
| Python Backend | Coordinates FAQ retrieval and Gemini API integration. |
| Custom FAQ Dataset | Contains 40 fashion retail question-and-answer pairs. |
| FAQ Retrieval System | Uses TF-IDF vectorization and cosine similarity to identify relevant FAQ answers. |
| Google Gemini API | Generates responses when no suitable FAQ answer is found. |

### System Workflow
1. The customer enters a question through the Streamlit interface.
2. The question is passed to the Python chatbot backend.
3. The FAQ retrieval system compares the question with the custom dataset.
4. TF-IDF vectorization and cosine similarity are used to calculate the similarity score.
5. If the similarity score meets the threshold of 0.25, the relevant FAQ answer is returned.
6. Otherwise, the question is passed to Google Gemini to generate a response.
7. The response is displayed through the Streamlit chat interface.

### 3. GitHub Collaboration Evidence
- Contributor activity screenshots
- Pull request and review evidence
- GitHub Issues and Project board screenshots
- Individual contribution records

### 4. Group Meeting Notes
- Meeting dates
- Tasks discussed
- Decisions made
- Responsibilities assigned

### 5. Presentation Materials
- Final presentation slides (PDF)
- Chatbot demonstration video link
- Screenshots of the completed interface

## Responsible Member

Azyra - Project Leader

## Status

Documentation is being prepared and will be updated
throughout project development.
