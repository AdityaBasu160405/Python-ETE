import streamlit as st
import matplotlib.pyplot as plt
import sqlite3
import numpy as py
import pandas as pd

def load_data():
    df=pd.read_csv("StudentPerformanceFactors.csv")
    return df
st.title("Student Performace Analytics and Management System")

DB_NAME="student_performance.db"



def create_database():
    conn=sqlite3.connect(DB_NAME,check_same_thread=False)
    c=conn.cursor()
    c.execute(''' CREATE TABLE IF NOT EXISTS student(
    id INT PRIMARY KEY,
    Hours_Studied INT,
    Attendance VARCHAR(20),
    Parental_Involvement VARCHAR(20),
    Access_to_Resources VARCHAR(20),
    Extracurricular_Activities VARCHAR(20),
    Sleep_Hours INT NOT NULL,
    Previous_Scores INT NOT NULL,
    Motivation_Level VARCHAR(20),
    Internet_Access VARCHAR(20),
    Tutoring_Sessions INT NOT NULL,
    Family_Income INT NOT NULL,
    Teacher_Quality VARCHAR(20),
    School_Type VARCHAR(20),
    Peer_Influence VARCHAR(20),
    Physical_Activity INT,
    Learning_Disabilities VARCHAR(20),
    Parental_Education_Level VARCHAR(20),
    Distance_from_Home VARCHAR(20),
    Gender VARCHAR(20),
    Exam_Score INT)  ''')

    c.execute('''INSERT INTO student(id, Hours_Studied, Attendance, Parental_Involvement, Access_to_Resources, Extracuricular_Activities, Sleep_Hours, Previous_Scores, Motivation_Level, Internet_Access, Tutoring_Sessions, Family_Income, Teacher_Quality, School_Type, Peer_Influence, Physical_Activity, Learning_Disabilities, Parental_Education_Level, Distance_from_Home, Gender, Exam_Score ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?) ''',df=load_data())
    c.execute('''SELECT * FROM student LIMIT 10''')
    c.execute('''UPDATE Hours_Studied=24 in student WHERE Hours_Studied<=23 ''')
    c.execute('''DELETE Parental_Invoment FROM student WHERE id=10''')

    c.close()

create_database()

df=load_data()

st.subheader("Dataset Info:")
st.write(df.head())
st.write(df.describe())

st.subheader("Dataset Statistics:")
st.write(f"{df['Exam_Score'].mean():.2f}")
st.write(f"{df['Exam_Score'].median():.2f}")
st.write(f"{df['Exam_Score'].mode():.2f}")
st.write(f"{df['Exam_Score'].std():.2f}")

st.write(f"{df['Hours_Studied'].max()}")
st.write(f"{df['Hours_Studied'].min()}")

st.write(f"{df['Exam_Score']>80}")

average_examScore=py.mean(f"{df['Exam_Score']}")
st.write(f"Average exam_score:{average_examScore}")

average_attendance=py.mean(f"{df['Attendance']}")
st.write(f"Average attendance:{average_attendance}")

average_studyHours=py.mean(f"{df['Hours_Studied']}")
st.write(f"Average Study Hours:{average_studyHours}")

st.bar_chart(data=df['Exam_Score'],x_label="id",y_label="Marks",color="red")










