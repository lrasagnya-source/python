import streamlit as st

st.title("This is my first app")
name = st.text_input("Enter your name")
if st.button("Submit"):
    st.write("Hello", name)
    age= st.number_input("Enter your age",min_value=1, max_value=100)
    st.write("Age:",age)
    branch = st.selectbox("Select any one option",["CSE", "ECE", "EEE", "CS", "IT"])
    st.write(branch)
    skills = st.multiselect("select multiplr option:",["Python "])