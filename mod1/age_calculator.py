import streamlit as st
from datetime import date
st.title("Welcome to Age Calculator!")
st.subheader("We will calculate your age by knowing your dob.")

today=date.today()
st.write(f"Today is {today}")

dob=st.date_input("Select your dob")
st.write(f"Your dob is:{dob}")

age=today.year-dob.year

if(today.month,today.day)<(dob.month,dob.day):
    age-=1

if(age<0):
    st.write("Invalid dob !")

else:
    st.write(f"Your age is : {age}")