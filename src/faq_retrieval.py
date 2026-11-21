
# StyleAssist - Fashion FAQ Retrieval
# Developer: Saiyidah

from pathlib import Path
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Locate FAQ dataset
PROJECT_ROOT = Path(__file__).resolve().parent.parent
FAQ_FILE = PROJECT_ROOT / "data" / "fashion_faq.csv"


def get_faq_response(question):
    """
    Retrieve the most relevant fashion FAQ answer
    using TF-IDF and cosine similarity.
    """

    if not isinstance(question, str) or not question.strip():
        return None

    # Load FAQ dataset
    df = pd.read_csv(FAQ_FILE)

    # Remove incomplete records
    df = df.dropna(subset=["Question", "Answer"])

    if df.empty:
        return None

    # Extract FAQ questions
    faq_questions = df["Question"].astype(str).tolist()

    # Convert FAQ questions into TF-IDF vectors
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    faq_vectors = vectorizer.fit_transform(faq_questions)

    # Convert customer question into a vector
    customer_vector = vectorizer.transform([question])

    # Calculate similarity
    similarity_scores = cosine_similarity(
        customer_vector,
        faq_vectors
    )[0]

    # Find the most similar FAQ
    best_index = similarity_scores.argmax()
    best_score = similarity_scores[best_index]

    # Minimum similarity threshold
    if best_score < 0.25:
        return None

    return str(df.iloc[best_index]["Answer"])


if __name__ == "__main__":

    test_questions = [
        "What sizes are available?",
        "How long does delivery take?",
        "Can I return an item?",
        "How much is delivery?",
        "Can I pay using online banking?",
        "How do I track my order?",
        "Do you offer student discounts?",
        "What should I do if my item arrives damaged?"
    ]

    for question in test_questions:

        response = get_faq_response(question)

        print("\nCustomer:", question)
        print("StyleAssist:", response)