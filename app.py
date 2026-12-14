
import streamlit as st
from chatbot import get_response

# Page configuration
st.set_page_config(
    page_title="AI FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Page heading
st.title("🤖 AI FAQ Chatbot")
st.caption("Ask me anything about college services!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

        if "score" in message:
            st.caption(
                f"Similarity Score: {message['score']}"
            )

# User input
user_input = st.chat_input("Type your question here...")

if user_input:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # Generate chatbot response
    response, score = get_response(user_input)

    # Display chatbot response
    with st.chat_message("assistant"):
        st.write(response)
        st.caption(
            f"Similarity Score: {round(score, 2)}"
        )

    # Save chatbot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "score": round(score, 2)
    })

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
