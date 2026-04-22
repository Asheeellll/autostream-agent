import streamlit as st
from rag.rag_pipeline import create_vectorstore, retrieve
from utils.intent import detect_intent
from utils.lead import capture_lead

# Load vectorstore once
@st.cache_resource
def load_vs():
    return create_vectorstore()

vectorstore = load_vs()

# Page config
st.set_page_config(page_title="AI Lead Agent", layout="centered")

st.title("🤖 AI Sales Assistant")
st.markdown("Ask about pricing or get started 👇")

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

if "show_form" not in st.session_state:
    st.session_state.show_form = False

# User input
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append(("user", user_input))

    intent = detect_intent(user_input)

    # Greeting
    if intent == "greeting":
        response = "Hey there 👋 I can help you with pricing or getting started. Try asking about our plans."
        st.session_state.messages.append(("agent", response))
        st.session_state.show_form = False

    # High intent → lead capture
    elif intent == "high_intent":
        response = "🔥 You seem interested! Please enter your details below."
        st.session_state.messages.append(("agent", response))
        st.session_state.show_form = True

    # RAG response
    else:
        docs = retrieve(user_input, vectorstore)
        response = "\n".join([f"- {d}" for d in docs])
        st.session_state.messages.append(("agent", response))
        st.session_state.show_form = False

# Display chat
for role, msg in st.session_state.messages:
    if role == "user":
        st.chat_message("user").write(msg)
    else:
        st.chat_message("assistant").write(msg)

# Lead form
if st.session_state.show_form:
    with st.form("lead_form"):
        st.subheader("📩 Enter your details")
        name = st.text_input("Name")
        email = st.text_input("Email")

        submitted = st.form_submit_button("Submit")

        if submitted:
            msg = capture_lead(name, email)
            st.success(msg)
            st.session_state.show_form = False