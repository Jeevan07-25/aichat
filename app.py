import streamlit as st 
from openai import OpenAI

# Page configuration
st.set_page_config(
    page_title="AI Chat Assistant",
    page_icon="🤖",
    layout="centered"
)

# Custom instructions
st.sidebar.title("Settings")

instructions = st.sidebar.text_area(
    "Custom Instructions",
    value="You are a helpful and friendly AI assistant."
)

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Application title
st.title("🤖 AI Chat Assistant")
st.write("Welcome! Ask me anything.")

# API key
api_key = st.sidebar.text_input(
    "OpenAI API Key",
    type="password"
)

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    if not api_key:
        st.warning("Please enter your OpenAI API key in the sidebar.")
    else:
        try:
            client = OpenAI(api_key=api_key,base_url="https://api.groq.com/openai/v1")

            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=[
                            {"role": "system", "content": instructions}
                        ] + st.session_state.messages
                    )

                    answer = response.choices[0].message.content
                    st.markdown(answer)

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as e:
            st.error(f"An error occurred: {e}")