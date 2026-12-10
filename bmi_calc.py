import streamlit as st
from PIL import Image
import pandas as pd
st.title("BMI Calculator")
st.info("A calculator to categorize you based on your weight")
name=st.text_input("Enter name:")
height=st.number_input("Enter height:")
weight=st.number_input("Enter weight:")

if st.button("Calculate BMI"):
    BMI=weight/(height ** 2)
    st.write(f"BMI:${BMI:.2f}")

    if BMI<=18.5:
        st.write("Underweight")
    elif BMI>=18.5 and BMI<=24.5:
        st.write("Normal weight")
    elif BMI>=24.5 and BMI<=55.5:
        st.write("Overweight")
    else:
        img=Image.open("meme.gif")
        st.image(img,width=400)

