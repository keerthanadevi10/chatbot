import streamlit as st
import google.generativeai as genai

# Configure API keypip 
genai.configure(api_key="AIzaSyBZOzS6Ie4aFVVwM-tf3iNpsOx3UceVxuk")

# Load modelS
model = genai.GenerativeModel("models/gemini-2.5-flash")


st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")

st.title("🤖 Gemini AI Chatbot")
st.write("Simple chatbot using Gemini API + Streamlit")

# Initialize chat historygoostreamlit
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
prompt = st.chat_input("Type your message...")

if prompt:
    # Show user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Get Gemini response
    response = model.generate_content(prompt)

    # Show bot reply
    reply = response.text
    st.chat_message("assistant").markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
