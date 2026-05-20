import streamlit as st
import ollama
import time

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(page_title="🤖 Thinking Bot", layout="wide")
st.title("🤖 Thinking Bot (Jargon Edition)")

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = """You are a technical AI assistant.
Always think before replying.
Respond using jargon and exactly 4 words.
Show thinking steps before final reply.
"""

if "temp_prompt" not in st.session_state:
    st.session_state.temp_prompt = st.session_state.system_prompt

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.header("⚙️ Settings")
    model = st.selectbox("Choose model", ["gemma3:latest"])
    temperature = st.slider("Temperature", 0.0, 1.5, 0.8, 0.1)

    st.subheader("🧠 System Prompt")
    st.session_state.temp_prompt = st.text_area(
        "Edit AI behavior:",
        value=st.session_state.temp_prompt,
        height=150
    )

    if st.button("✅ Apply System Prompt"):
        st.session_state.system_prompt = st.session_state.temp_prompt
        st.success("System prompt applied!")

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# -----------------------------
# Main Chat Area
# -----------------------------
chat_col, info_col = st.columns([3,1])

with chat_col:
    st.markdown("### Chat")

    # Display system prompt
    with st.container():
        st.markdown(
            f"""
            <div style="background-color:#f0f2f6; padding:10px; border-radius:10px;">
            <b>System Prompt:</b><br>{st.session_state.system_prompt}
            </div>
            """,
            unsafe_allow_html=True
        )

    # Render previous messages
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(
                f"""<div style="background-color:#DCF8C6; padding:10px; border-radius:10px; margin:5px 0;">
                <b>You:</b> {msg['content']}</div>""",
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"""<div style="background-color:#f0f2f6; padding:10px; border-radius:10px; margin:5px 0;">
                <b>Thinking Bot:</b> {msg['content']}</div>""",
                unsafe_allow_html=True
            )

    # Chat input
    user_input = st.chat_input("Type your message here...")

    if user_input:
        # Store user message
        st.session_state.messages.append({"role":"user","content":user_input})

        # Show thinking process
        thinking_msg = st.empty()
        thinking_msg.markdown(
            """<div style="background-color:#FFFACD; padding:10px; border-radius:10px;">
            🤔 Bot is thinking...</div>""",
            unsafe_allow_html=True
        )
        time.sleep(2)  # simulate thinking delay

        # Build conversation with system prompt
        full_conversation = [{"role":"system","content":st.session_state.system_prompt}] + st.session_state.messages

        # Get AI response
        response = ollama.chat(
            model=model,
            messages=full_conversation,
            options={"temperature":temperature}
        )
        reply = response["message"]["content"]

        # Replace thinking message with final reply
        thinking_msg.markdown(
            f"""<div style="background-color:#f0f2f6; padding:10px; border-radius:10px; margin:5px 0;">
            <b>Thinking Bot:</b> {reply}</div>""",
            unsafe_allow_html=True
        )

        # Store assistant reply
        st.session_state.messages.append({"role":"assistant","content":reply})
