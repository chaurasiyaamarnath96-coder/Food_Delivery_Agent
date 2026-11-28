import streamlit as st
import requests


# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="Food Delivery Agent",
    page_icon="🤖",
    layout="wide"
)


# -----------------------------
# SIDEBAR
# -----------------------------

with st.sidebar:

    st.title("🤖 AI Agent")

    st.markdown("---")

    st.write(
        """
        ### Features
        
        ✅ RAG
        
        ✅ FAISS
        
        ✅ LangGraph
        
        ✅ Tool Calling
        
        ✅ Memory
        
        ✅ Ollama
        """
    )

    st.markdown("---")

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.rerun()


# -----------------------------
# TITLE
# -----------------------------

st.title(
    "🍔 Food Delivery AI Agent"
)

st.caption(
    "Powered by LangGraph + FastAPI + Ollama"
)


# -----------------------------
# SESSION STATE
# -----------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []


# -----------------------------
# DISPLAY HISTORY
# -----------------------------

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


# -----------------------------
# CHAT INPUT
# -----------------------------

prompt = st.chat_input(
    "Ask anything..."
)


if prompt:

    # show user message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message(
        "user"
    ):
        st.markdown(prompt)

    # call backend

    with st.chat_message(
        "assistant"
    ):

        with st.spinner(
            "Thinking..."
        ):

            try:

                response = requests.post(

                    "http://127.0.0.1:8000/chat",

                    json={
                        "message": prompt
                    },

                    timeout=300
                )

                if response.status_code == 200:

                    data = response.json()

                    answer = data.get(
                        "response",
                        "No response received."
                    )

                else:

                    answer = (
                        f"Server Error: "
                        f"{response.status_code}"
                    )

            except Exception as e:

                answer = (
                    f"Connection Error:\n\n{str(e)}"
                )

        st.markdown(
            answer
        )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )