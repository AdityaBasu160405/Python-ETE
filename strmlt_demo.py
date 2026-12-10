import streamlit as st
import pandas as pd
from PIL import Image
st.title("WANDA IS BAAAAAACCKKKK!!!")
st.write("The Avengers are cooked!")
st.subheader("Will the Avengers Win?")
st.radio("Choose your opinion:",["Probably","No","Nah, they're f***ed"])
st.markdown("### James Gunn got fired! 😭")
img=Image.open("meme.jpeg")
st.image(img, width=400)
st.success("Yeah, the DCU's done...")
st.write("Is the DCU done?")
st.checkbox("Yes, it's done")
st.checkbox("No, it'll be fine")
st.selectbox("Choose your favorite Avatar:",["Aang","Korra","Pavi","Nisha"])
favorite_avenger=st.multiselect("Choose your favorite Avenger:",["Iron Man","Captain America","Thor","Hulk","Black Widow","Hawkeye"])
st.write("You selected",len(favorite_avenger))
st.button("Hit me!")
if st.button("Info"):
    st.text("You are spared")
name=st.text_input("Enter your favorite car model:","Type here...")
if st.button("Submit"):
    result=name.title() 
    st.success(result)
level=st.slider("Choose a level",min_value=1,max_value=5)
st.write(f"Selected level:{level}")
img2=Image.open("r34.jpeg")
st.image(img2,width=600)

data={"Name":["Peter","Gwen","Miles"],
      "Marks":[99,87,78]}
df=pd.DataFrame(data)
st.title("Student Marks")
st.dataframe(df)
st.table(df)
st.date_input("Enter a date:")


