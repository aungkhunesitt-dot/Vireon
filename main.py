
import streamlit as st

st.title("My First Website")
st.header("Welcome to Python Coding!")

name = st.text_input("Enter your name")

if st.button("Say Hello"):
    st.success(f"Hello, {name}!")
    st.balloons()
