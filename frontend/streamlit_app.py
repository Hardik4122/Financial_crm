
import streamlit as st
import requests
import uuid

BACKEND_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(page_title="Financial CRM Bot", page_icon="💬")

st.title("💼 Financial Advisory Chatbot")

# Create session id
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "initialized" not in st.session_state:
    st.session_state.initialized = False
# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Hello! I'm your financial advisory assistant.To get started, please tell me your name."
    })

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box
user_input = st.chat_input("Type your message...")

if user_input:

    # Show user message
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    payload = {
        "session_id": st.session_state.session_id,
        "message": user_input
    }

    try:
        res = requests.post(BACKEND_URL, json=payload)
        data = res.json()
        bot_reply = data["reply"]
    
        if "captured_data" in data:
            st.sidebar.subheader("Captured Lead Data")
            st.sidebar.json(data["captured_data"])

    except:
        bot_reply = "⚠️ Backend not running."

    st.chat_message("assistant").markdown(bot_reply)
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_reply}
    )

