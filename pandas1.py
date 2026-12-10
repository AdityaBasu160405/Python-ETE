import pandas as pd

#Series creatiion and displaying marks of students
# marks=pd.Series([85,72,90,65,95])
print("Marks of Students:")
marks = pd.Series([85, 72, 90, 65, 95])
print(marks)
print("\n")

#displaying student details using DataFrame and setting studentID as index and displaying them.
print("Student Details:")
student_details={
    "Name":["Anu","Rahul","Meera","John","Priya"],
    "Age":[20,21,19,22,20],
    "Marks":[85,72,90,65,95]
}

df=pd.DataFrame(student_details)
df.index=['S101','S102','S103','S104','S105']
print(df)
print("\n")

#diplaying names and marks columns
print("Names and Marks of Students:")
columns=df[['Name','Marks']]
print(columns)
print("\n")

#label based selection. displaying details of S103 using loc[]

print("Details of Student S103:")
detail=df.loc['S103']
print(detail)
print("\n")

#position based indexing. using iloc[] to display details of first three students
print("Details of First Three Students:")
details_3=df.iloc[0:3]
print(details_3)
print("\n")

#Boolean indexing. displaying details of students who scored more than 80 marks
print("Details of Students who scored more than 80 marks:")
coditional_details=df[df['Marks']>80]
print(coditional_details)
print("\n")

#Multiple Conditions. displaying details of students who are 20 years old and scored more than 80 marks
print("Details of Students who are 20 years old and scored more than 80 marks:")
multiple_conditions=df[(df['Age']==20) & (df['Marks']>80)]
print(multiple_conditions)
print("\n")

#Single Value selection. displaying marks of student S105 using at[]
print("Marks of Student S105:")
single_value=df.at['S105','Marks']
print(single_value)
print("\n")

#Data Slicing. Displaying the first two and last two records using head() and tail()
print("First Two Records of Students:")
first_two=df.head(2)
print(first_two)
print("\n")
print("Last Two Records of Students:")
last_two=df.tail(2)
print(last_two)
print("\n")