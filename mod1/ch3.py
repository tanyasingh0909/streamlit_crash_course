import streamlit as st

st.title("Chai Taste Poll")

col1,col2=st.columns(2)

with col1:
    st.header("masala Chai")
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS0djctR7mpK5WP1BsEtlOPtGW6bC05szh64wEzakWdQvJGm65q4w52ZLo&s",width=200)
    vote1=st.button("Vote Masala Chai")

with col2:
   st.header("Adrak Chai")
   st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRBF5dSZx0-oMu_KfhuHwj3O65p2KGHdkP0A_XyWXuF-m3CrGuiHS6_pmU&s",width=200)
   vote2=st.button("Vote Adralk Chai")

if vote1:
    st.success("Thanks for voting Masala Chai")

elif vote2:
    st.success("Thanks for voting Adrak Chai")

name=st.sidebar.text_input("Enter your name")
tea=st.sidebar.selectbox("Choose your chai",["Masala","kesar","adrak"])
st.write(f"Welcome {name} and your {tea} chai v  is getting ready")

with st.expander('Show chai making instructioins'):
    st.write(""""
    1.Boil water with tea leaves
    2.Add milk and spices
    3.Serve hot
             """)
    
st.markdown('### Welcome to Chai App')
st.markdown('> ')