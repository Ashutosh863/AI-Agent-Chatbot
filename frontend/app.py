import os
import uuid

import requests
import streamlit as st

# Set API_URL in the environment (or Streamlit secrets) to use another backend
API_URL = os.getenv("API_URL", "https://ai-agent-backend-3db9.onrender.com/chat")

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []


def ask_backend(message):
    """Return (reply, error). Exactly one of them is None."""
    try:
        res = requests.post(
            API_URL,
            json={"session_id": st.session_state.session_id, "message": message},
            timeout=150,  # a sleeping free server needs over a minute to start
        )
        res.raise_for_status()
        return res.json()["response"], None
    except requests.Timeout:
        return None, "The server took too long to answer. Please send the message again."
    except (requests.RequestException, ValueError, KeyError):
        return None, "The server is not available right now. Please try again in a minute."


st.title("AI Agent Chatbot")
st.caption("The first reply can take about a minute while the free server wakes up.")


if st.button("New Chat"):
    st.session_state.session_id = str(uuid.uuid4())
    st.session_state.messages = []


for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])


user_input = st.chat_input("Type message", max_chars=4000)


if user_input:

    st.chat_message("user").write(user_input)

    with st.spinner("Thinking..."):
        response, error = ask_backend(user_input)

    if error:
        st.error(error)
    else:
        st.chat_message("assistant").write(response)

        st.session_state.messages.append({"role": "user", "content": user_input})
        st.session_state.messages.append({"role": "assistant", "content": response})
