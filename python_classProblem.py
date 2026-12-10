#Write a Python program to read the given CSV file, identify missing values, remove incomplete records, and replace
#missing numerical values using mean and median.

import pandas as pd
import numpy as np

df=pd.read_csv("student_missing_data.csv")
print("Missing values per column:\n",df.isnull().sum())
df_cleaned=df.dropna()
print("Cleaned DataFrame:\n",df_cleaned)
print("Missing values per column after cleaning:\n",df_cleaned.isnull().sum())
print("Replace missing numerical values using mean and median:")
df_filled = df.fillna(df.mean(numeric_only=True))
print("DataFrame with filled missing values:\n",df_filled)
df_filled_median = df.fillna(df.median(numeric_only=True))
print("DataFrame with filled missing values using median:\n",df_filled_median)

#Using the given CSV file, implement the following:
#Read and display the CSV file using Pandas.
df=pd.read_csv("student_missing_data.csv")
#Display the first five and last five records.
print("First five records:\n",df.head())
print("Last five records:\n",df.tail())
#Identify all missing values using isnull().
print("Missing values per column:\n",df.isnull().sum())
#Find the total number of missing values in the dataset.
print("Total missing values in the dataset:",df.isnull().sum().sum())
#Display only the students whose Python marks are missing.
print("Students with missing Python marks:\n",df[df['Python'].isnull()])
#Remove rows containing any missing values.
df_cleaned=df.dropna()
print("Cleaned DataFrame:\n",df_cleaned)
#Replace missing Python marks with the mean.
df['Python'] = df['Python'].fillna(df['Python'].mean())
#Replace missing DBMS marks with the median.
df['DBMS'] = df['DBMS'].fillna(df['DBMS'].median())
#Replace missing Attendance with the mean.
df['Attendance'] = df['Attendance'].fillna(df['Attendance'].mean())
#Save the cleaned dataset into a new CSV file named cleaned_student_data.csv.
df.to_csv("cleaned_student_data.csv", index=False)


