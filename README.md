# StyleAssist: AI-Powered Customer Service Chatbot for Fashion Retail 
[This chatbot assists customers of a fashion retail store by answering enquiries about products, sizes, availability, delivery, payments, and return policies.]
 
## Team
| Name                                  | GitHub username | Role               |
| Nur Azyra Alya binti Md Isham         | azyralya        | Project Leader     |
| Siti Khadijah binti Mohd Pariff       | khadijahpariff  | Frontend Developer |
| Siti Norhaida Azmina binti Mohd Yunus | haidaazmina     | Domain Specialist  |
| Nurul Saiyidah binti Mohd Rohim       | saiyidahrohim   | Backend Developer  |
 
## Domain and Dataset
**Domain:** Customer Service – Fashion Retail

**Fictional Retailer:** StyleHub

StyleAssist is an AI-powered customer service chatbot designed to answer common customer enquiries for StyleHub, a fictional online fashion retailer.

The project uses a custom FAQ dataset stored in `data/fashion_faq.csv`. The dataset contains **40 question-and-answer pairs**, exceeding the CSC649 minimum requirement of 30 pairs.

The dataset covers:

- Product information and clothing sizes
- Product availability
- Orders and checkout
- Delivery and shipping
- Payment methods
- Returns, exchanges and refunds
- Discounts and promotions
- Customer support

The CSV file contains two columns: `Question` and `Answer`.

The FAQ dataset supports StyleAssist's retrieval functionality by providing predefined answers to common customer service questions.

**Dataset provenance:** The original sources, preparation methods and any generative AI assistance used to create the dataset are pending confirmation from the dataset contributor.

For additional dataset documentation, see [`data/README.md`](data/README.md).
 
## Architecture
StyleAssist uses a hybrid chatbot architecture that combines FAQ retrieval with Google Gemini AI as a fallback.

### Backend Workflow

1. The customer submits a question to StyleAssist.
2. `src/chatbot_backend.py` validates the input.
3. `src/faq_retrieval.py` searches the custom FAQ dataset using TF-IDF and cosine similarity.
4. If the highest similarity score is at least `0.25`, the matching FAQ answer is returned.
5. Otherwise, `src/gemini_backend.py` sends the question and a fashion retail customer-service prompt to the configured Gemini model.
6. The backend returns the FAQ answer, generated response, or an appropriate error message.

### Main Components

| Component | File | Purpose |
|---|---|---|
| Chatbot backend | `src/chatbot_backend.py` | Validates questions and selects FAQ retrieval or Gemini fallback |
| FAQ retrieval | `src/faq_retrieval.py` | Uses TF-IDF and cosine similarity to retrieve FAQ answers |
| Gemini integration | `src/gemini_backend.py` | Generates responses when no FAQ match is found |
| Custom dataset | `data/fashion_faq.csv` | Stores 40 fashion retail question-and-answer pairs |
| User interface | `app/main.py` | Streamlit frontend for customer interaction |

### System Flow

```text
Customer Question
        |
        v
Input Validation
        |
        v
FAQ Retrieval (TF-IDF + Cosine Similarity)
        |
        v
Best Similarity Score >= 0.25?
        |
   +----+----+
   |         |
  Yes        No
   |         |
   v         v
FAQ Answer   Gemini API
   |         |
   +----+----+
        |
        v
Chatbot Response
```

The FAQ retrieval method is used first. Gemini is called only when no FAQ match meets the similarity threshold.
 
## Model
[Google Gemini API, why, and the main parameters]
 
## How to run
[Install packages, set up .env, start the app]
 
## Demo
[Link to the video, and screenshots]
 
## Limitations
[What the chatbot cannot do, and where it makes mistakes]
 
## GenAI use
[Which tools you used, and for what]
