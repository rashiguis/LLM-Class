import streamlit as st
import ollama

st.title("Chat Bot V1")

st.session_state.messages = []

user_input = st.text_input("You:")

if user_input:
    st.session_state.messages.append({'role':'user',"content":user_input})

    responce = ollama.chat(
        model="gemma3:latest",
        messages=st.session_state.messages
    )

    reply=responce["message"]["content"]
    st.session_state.messages.append({'role':'assistant',"content":reply})    
    st.write("Bot: ",reply)

