import re

email=input("Enter email:")
password=input("Enter password:")

pattern1=r"[\w.-]+@[\w.-]+\.\w[christuniversity.in]+"

pattern2=r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"

if re.fullmatch(pattern1,email):
	print("Valid email")
else:
	print("Invalid email")

if re.fullmatch(pattern2,password):
	print("Valid password")
else:
	print("Inavlid password")

