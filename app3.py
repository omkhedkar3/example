import streamlit as st

st.title("some basic commands like slider button etc")

age=st.slider("select your age",1,100,)
city= st.selectbox("select your city",["pune","mumbai","banglore","chennai"])


if st.button("submit"):
    st.write(f"your age is {age} and your city is {city}")