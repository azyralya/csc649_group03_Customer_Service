
import streamlit as st

st.set_page_config(
    page_title="StyleAssist",
    page_icon="👗",
    layout="centered"
)

st.title("👗 StyleAssist")
st.subheader("AI-Powered Fashion Customer Service Chatbot")

st.write("Welcome to StyleHub!")
st.write(
    "I'm StyleAssist, your fashion shopping assistant. "
    "I can help you with clothing sizes, products, "
    "delivery, payments, and returns."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Ask me a fashion question...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    bot_reply = (
        "Thank you for your question! "
        "My AI response feature is coming soon."
    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })

    with st.chat_message("assistant"):
        st.write(bot_reply)
