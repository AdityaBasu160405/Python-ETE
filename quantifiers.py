import re

result="Arun scored 76, Meera scored 89, Rahul scored 45."

marks=re.findall(r"\d+",result)

print(marks)

marks1=[int(x) for x in marks]

print(marks1)

text="Hello MCA_2026! Welcome Students."

result=re.findall(r"\w+",text)

print(result)

text2='''
Rahul:9876543210
Anu:8123456789
Office:2233445566
'''

numbers=re.findall(r"[6-9]\d{9}",text2)

print(numbers)

text3="Python,Java;C++ JavaScript"

result2=re.split(r"[,;\s]+",text3)

print(result2)

email=input("Enter email:")

pattern=f"[\w.-]+@[\w.-]+\.\w+"

if re.fullmatch(pattern,email):
	print("Valid")
else:
	print("Invalid")

