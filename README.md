# StyleAssist: AI-Powered Customer Service Chatbot for Fashion Retail 
This chatbot assists customers of a fashion retail store by answering enquiries about products, sizes, availability, delivery, payments, and return policies.
 
## Team
| Name | GitHub username | Role |
|---|---|---|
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
### AI Model and API

StyleAssist integrates the Google Gemini API using the `google-genai` Python SDK.

The model configured in `src/gemini_backend.py` is `gemini-3.5-flash`. This is the model identifier specified in the project code.

Gemini is used as a fallback when the FAQ retrieval component cannot find a sufficiently similar question in the custom dataset.

### Reason for Using Gemini

Gemini allows StyleAssist to generate responses to customer questions that are not covered by the predefined FAQ dataset, including general fashion advice and outfit recommendations.

### Model Configuration

| Setting | Configuration |
|---|---|
| AI provider | Google Gemini |
| Configured model identifier | `gemini-3.5-flash` |
| Python SDK | `google-genai` |
| API key environment variable | `GEMINI_API_KEY` |
| API method | `client.models.generate_content()` |
| Temperature | Not explicitly configured |
| Maximum output tokens | Not explicitly configured |
| Gemini fallback condition | FAQ similarity score below `0.25` |

### Prompt Design

The Gemini prompt instructs StyleAssist to:

- Act as a friendly fashion retail customer service assistant.
- Answer customer questions politely and clearly.
- Focus on clothing, sizing, fashion recommendations, delivery, returns, payments and orders.
- Avoid inventing store-specific policies.
- Recommend contacting store support when policy information is uncertain.

### Error Handling

The backend checks whether `GEMINI_API_KEY` is available before making an API request.

If the API key is missing, the model returns no text, or an API exception occurs, the chatbot returns an appropriate fallback message instead of displaying technical error details to the customer.

### Integration with FAQ Retrieval

StyleAssist searches the custom FAQ dataset first using TF-IDF and cosine similarity. If the highest similarity score is at least `0.25`, the matching FAQ answer is returned directly. Otherwise, the customer question is sent to Gemini with the customer service prompt.

This implementation uses retrieval-first processing with an AI fallback; retrieved FAQ answers are not injected into Gemini prompts.
 
## How to Run
### Prerequisites

- Python 3 installed
- Git installed
- Internet connection for Gemini API requests
- A valid Google Gemini API key for AI-generated responses

### Step 1: Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/azyralya/csc649_group03_Customer_Service.git
cd csc649_group03_Customer_Service
```

### Step 2: Install Dependencies

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

The project uses Streamlit, Google GenAI, python-dotenv, scikit-learn and pandas.

### Step 3: Configure the Gemini API Key

1. Find `.env.example` in the project root folder.
2. Create a new file named `.env` in the same folder.
3. Add the following line to `.env`:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

Replace the placeholder with your own valid API key. Do not commit `.env` or share your API key publicly.

### Step 4: Run StyleAssist

From the project root folder, start the Streamlit application:

```bash
python -m streamlit run app/main.py
```

Open the local URL displayed by Streamlit in your browser.

### Step 5: Test the Chatbot

Try asking:

- What sizes are available at StyleHub?
- How long does delivery take?
- What is the return policy?
- Can you suggest a smart-casual outfit?

StyleAssist searches the custom FAQ dataset first. If no sufficiently similar FAQ is found, it attempts to generate an answer using Gemini.

**Note:** FAQ retrieval can work without a Gemini API key, but Gemini fallback responses require a valid API key and an available API service.
 
## Demo
[Link to the video and screenshots]

<img width="940" height="439" alt="image" src="https://github.com/user-attachments/assets/229effe5-1b1a-40a4-90f7-659efcdaf3fb" />
Figure 1: StyleAssist Chatbot Welcome Interface
<img width="940" height="428" alt="image" src="https://github.com/user-attachments/assets/012bf514-0409-4a5b-9f12-b7fe794147f8" />
Figure 2: StyleAssist Chatbot FAQ Conversation
<img width="940" height="427" alt="image" src="https://github.com/user-attachments/assets/237d2069-16fa-4730-8118-02eaa4ba8def" />
Figure 3: StyleAssist Fashion Recommendation Conversation
 
## Limitations

StyleAssist is an academic prototype designed to demonstrate AI-powered customer service for StyleHub, a fictional fashion retailer.

The system has the following limitations:

1. **Limited FAQ Dataset:** The chatbot uses 40 predefined question-and-answer pairs. Questions outside the dataset may not have a matching FAQ answer.

2. **Similarity-Based Retrieval:** The FAQ retrieval component uses TF-IDF and cosine similarity with a threshold of `0.25`. It may occasionally select an incorrect or less relevant answer when questions contain similar words but have different meanings.

3. **Gemini API Dependency:** AI-generated responses require a valid Gemini API key, an internet connection and an available API service. If the API is unavailable, the chatbot displays a fallback message.

4. **Potential AI Inaccuracies:** Gemini-generated responses may be incomplete, inaccurate or inconsistent. The prompt instructs Gemini not to invent store-specific policies, but this cannot guarantee that every generated response will be correct.

5. **Fictional Store Information:** StyleHub is a fictional retailer. Its product information, shipping fees, delivery estimates and return policies are examples created for this academic project.

6. **No Live Retail System Integration:** The supplied backend does not connect to a live inventory, order tracking, payment or customer account database. Therefore, the chatbot cannot independently verify actual stock levels, process payments or check real customer orders.

7. **English-Focused FAQ Retrieval:** The FAQ dataset is written in English, and the TF-IDF vectorizer uses English stop words. Questions written in other languages may not retrieve relevant FAQ answers reliably.

### Future Improvements

Possible improvements include expanding the FAQ dataset, refining the retrieval threshold, supporting multiple languages, improving AI response validation and integrating real-time retail information.
 
## GenAI Use

ChatGPT was used to support code understanding and project documentation. Google Gemini was integrated to generate chatbot responses when no suitable FAQ match was found.

The group reviewed and tested the results. Further details are provided in the official FSKM GenAI declaration.
