
import streamlit as st

from pathlib import Path
import sys

# Add the project root folder to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Import Saiyidah's chatbot backend
from src.chatbot_backend import get_chatbot_response

# Store the selected popular question
def handle_popular_question():
    selected = st.session_state.popular_questions

    if selected:
        st.session_state.pending_question = selected

    # Reset the selection after clicking
    st.session_state.popular_questions = None

# Function to clear chat and reset popular questions
def clear_chat_history():
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! 👋 Welcome to StyleHub!\n\n"
                "I'm StyleAssist, your AI-powered fashion shopping assistant.\n\n"
                "Feel free to ask me about clothing sizes, "
                "fashion recommendations, delivery, payments, or returns.\n\n"
                "How can I help you today?"
            )
        }
    ]

    st.session_state.popular_questions = None
    st.session_state.pop("pending_question", None)

st.set_page_config(
    page_title="StyleAssist",
    page_icon="👗",
    layout="centered"
)

# StyleAssist sidebar
with st.sidebar:
    st.title("👗 StyleAssist")

    st.markdown("### About StyleAssist")
    st.write(
        "StyleAssist is an AI-powered fashion customer "
        "service chatbot developed for StyleHub."
    )

    st.markdown("### How Can I Help?")
    st.markdown("""
    - 👕 Clothing sizes and products
    - 📦 Delivery and shipping
    - 🔄 Returns and exchanges
    - 💳 Payments and orders
    - ✨ Fashion recommendations
    """)

    st.divider()


    st.button(
        "🗑️ Clear Chat",
        use_container_width=True,
        on_click=clear_chat_history
    )

    st.divider()

    st.caption("CSC649 - Group 03")


st.title("👗 StyleAssist")
st.subheader("AI-Powered Fashion Customer Service Chatbot")

st.write("Welcome to StyleHub!")
st.write(
    "I'm StyleAssist, your fashion shopping assistant. "
    "I can help you with clothing sizes, products, "
    "delivery, payments, and returns."
)


# Display clickable suggested questions
st.markdown("### 💡 Popular Questions")

suggested_questions = [
    "What sizes are available at StyleHub?",
    "How long does delivery take?",
    "What is StyleHub's return policy?",
    "Can you suggest an outfit for a casual dinner?"
]

st.pills(
    "Choose a question:",
    suggested_questions,
    selection_mode="single",
    key="popular_questions",
    on_change=handle_popular_question
)



# Initialize chat history with a welcome message
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! 👋 Welcome to StyleHub!\n\n"
                "I'm StyleAssist, your AI-powered fashion shopping assistant.\n\n"
                "Feel free to ask me about clothing sizes, "
                "fashion recommendations, delivery, payments, or returns.\n\n"
                "How can I help you today?"
            )
        }
    ]


for message in st.session_state.messages:

    if message["role"] == "assistant":
        avatar = "👗"
    else:
        avatar = "👤"

    with st.chat_message(message["role"], avatar=avatar):
        st.write(message["content"])


# Get manually typed question
user_input = st.chat_input("Ask me a fashion question...")

# Process a popular question if one was clicked
if "pending_question" in st.session_state:
    user_input = st.session_state.pop("pending_question")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })


    with st.chat_message("user", avatar="👤"):
        st.write(user_input)



    # Get response from Saiyidah's backend
    with st.spinner("StyleAssist is thinking..."):
        bot_reply = get_chatbot_response(user_input)


    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })


    with st.chat_message("assistant", avatar="👗"):
        st.write(bot_reply)

# Chatbot footer
st.divider()

st.caption(
    "👗 StyleAssist | AI-Powered Fashion Customer Service Chatbot"
)

st.caption(
    "⚠️ AI-generated responses may contain inaccuracies. "
    "For confirmation of store policies, please contact "
    "StyleHub customer support."
)
