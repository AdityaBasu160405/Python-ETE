class calculator:
	def __init__(self,a,b):
		self.a=a
		self.b=b
	def sum(self):
		return self.a+self.b
	def diff(self):
		return self.a-self.b
	def mul(self):
		return self.a*self.b
	def quo(self):
		return self.a//self.b

class BMI:
	def __init__(self,height,weight):
		self.height=height
		self.weight=weight
	def bmi_index(self):
		return self.weight/(self.height**2)

calc=calculator(50,5)
print(calc.sum())
print(calc.diff())
print(calc.mul())
print(calc.quo())

index=BMI(100,9999999999)
print(index.bmi_index())