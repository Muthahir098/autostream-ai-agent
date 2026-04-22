import streamlit as st
from intent import detect_intent
from agent import generate_response
from lead_tool import mock_lead_capture

st.set_page_config(page_title="AutoStream AI", layout="centered")

st.title("🚀 AutoStream AI Assistant")
st.caption("Convert conversations into leads")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "lead_mode" not in st.session_state:
    st.session_state.lead_mode = False

if "name" not in st.session_state:
    st.session_state.name = ""

if "email" not in st.session_state:
    st.session_state.email = ""

if "platform" not in st.session_state:
    st.session_state.platform = ""

# Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    intent = detect_intent(user_input)

    if intent == "greeting":
        response = "Hey 👋 How can I help you today?"

    elif intent == "pricing":
        response = generate_response(user_input)

    elif intent == "high_intent":
        st.session_state.lead_mode = True
        response = "Awesome 🚀 Let’s get you started. Fill your details below 👇"

    else:
        response = generate_response(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response})

    st.rerun()

# Lead form (clean + stable)
if st.session_state.lead_mode:
    st.divider()
    st.subheader("📋 Enter your details")

    st.session_state.name = st.text_input("👤 Name", value=st.session_state.name)
    st.session_state.email = st.text_input("📧 Email", value=st.session_state.email)
    st.session_state.platform = st.text_input("🎥 Platform (YouTube/Instagram)", value=st.session_state.platform)

    if st.button("🚀 Submit"):
        if st.session_state.name and st.session_state.email and st.session_state.platform:
            mock_lead_capture(
                st.session_state.name,
                st.session_state.email,
                st.session_state.platform
            )

            st.success("🎉 Lead captured successfully!")

            st.session_state.lead_mode = False
            st.session_state.name = ""
            st.session_state.email = ""
            st.session_state.platform = ""
        else:
            st.warning("Please fill all fields")