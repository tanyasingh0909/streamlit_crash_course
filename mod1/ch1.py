import streamlit as st
st.title("Welcome to my first project")
st.subheader("I am learning streamlit here")
st.text("I am very excited")
st.write("It's Day-1")

day=st.selectbox("Choose your:",["Day-1","Day-2","Day-3"])
st.write(f"Nice! Its your {day}.All the best")
st.success("Congratulations")