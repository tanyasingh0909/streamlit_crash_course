import streamlit as st

st.title("Chai Maker App")

if st.button("Make Chai"):
   st.success("Your Chai is brewed")

add_masala=st.checkbox("Add Masala")

if add_masala:
   st.write("Masala added to your Chai")

tea_type=st.radio("Pick your ingredients:",["Milk","Water","Honey","Almond Milk"])
st.write(f"Selected ingredients:{tea_type}")

flavour=st.selectbox("Choose flavour:",["Ginger","Kesar","Tulsi"])
st.write(f"Selected Flavour:{flavour}")

sugar=st.slider("Sugar Level",0,5,2)
st.write(f"Sugar Level is:{sugar}")

cups = st.number_input("How many cups", min_value=1, max_value=10, step=1)
st.write(f"Selected cups:{cups}")

name=st.text_input("Enter your name")
if name:
   st.write(f"Welcome {name} ! Your chai is on the table")

dob=st.date_input("Select your date of birth")
st.write(f"Your dob is :{dob}")