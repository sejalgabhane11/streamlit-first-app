import streamlit as st
import pandas as pd
import numpy as np

st.title("My First Streamlit App")
st.write(":streamlit: Hello Sejal Gabhane")
st.text("Lets Start")

name=st.text_input("Enter name:")
if st.button("Greet"):
    st.success(f"Hello, {name}")

    df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
    st.line_chart(df)
    st.bar_chart(df)

    st.sidebar.title("Navigation")
   st.sidebar.image(
    "https://media.newindianexpress.com/newindianexpress%2F2025-09-22%2F96hvdrru%2F1000226282.avif?rect=7%2C0%2C633%2C356&w=480&auto=format%2Ccompress&fit=max",
    caption="Shinchan"
)
    st.sidebar.video("https://www.youtube.com/watch?v=udgrClXV26Y")

    
   #upload csv file
upload_csv=st.file_uploader("upload a csv file",type='csv')
if upload_csv:
    df=pd.read_csv(upload_csv)
    st.dataframe(df)

st.header("This is a Header")
st.subheader("This is Subheader")
st.markdown("**Bold**, *Italic*, 'code' [Link](http://streamlit.io)" )
st.code("for i in range(5) print(i)",language="python")

st.text_input("What is your Name?")
st.text_area("Write something....")
st.number_input("Pick a number",min_value=0,max_value=100)
st.slider("choose a range",0,100)
st.selectbox("select a fruit",["Apple","Banana","Mango"])
st.multiselect("choose toppings",["cheese","Tomato","Olive"])
st.radio("pick one",["option A","option B"])
st.checkbox("I agree to the items")

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.plot([1,2,3],[1,4,9])
st.pyplot(fig)