import streamlit as st
import google.generativeai as genai

st.title("welcome to ai chat bot")

user_input=st.text_input("ask me anything")

genai.configure(api_key="AIzaSyCAtFBnogKcTH2Pp33BUaxup4GUHwUYZKQ")


model = genai.GenerativeModel("models/gemini-2.5-flash")

if user_input:
    response = model.generate_content(user_input)
    st.write("AI Response:", response.text)
