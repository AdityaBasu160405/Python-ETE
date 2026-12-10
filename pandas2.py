import pandas as pd

#Create a dataframe for shop sales analysis and set Product as index
data={
    "Product":["Notebook","Pen","Pencil","Eraser","Marker"],
    "Quantity":[10,20,15,8,6],
    "Unit Price":[40,10,5,8,25]
}
df=pd.DataFrame(data)
df.set_index('Product',inplace=True)
print(df)

#Display dataframe and its index labels
print("\nDataframe:\n",df)
print("\nIndex Labels:\n",df.index)

#Create new column Total = Quantity * Unit Price
df['Total']= df['Quantity'] * df['Unit Price']
print("\nDataframe with Total:\n",df)

#Increase Unit Price by 2rs for every product; store the result in a new column Updated Price
df['Updated Price']=df["Unit Price"]+2
print("\nDataframe with Updated Price:\n",df)

#Calculate Updated Total = Quantity * Updated Price and store them in a new column Updated Total
df['Updated Total']= df['Quantity'] * df['Updated Price']
print("\nDataframe with Updated Total:\n",df)

#Display whose Updated Total is greater than 150
print("\nProducts with Updated Total greater than 150:\n",df[df["Updated Total"]>150])

#Use comparison operators to display True/False for products whose Quantity >= 10
print("\nProducts with Quantity >= 10:\n",df["Quantity"]>=10)

#Create two Series: A = {Pen: 10, Pencil: 20, Eraser: 30} and B = {Pen: 2, Eraser: 5, Marker: 8}. Display A + B; # then use A.add(B, fill_value=0) and compare the outputs.
A= pd.Series({"Pen":10, "Pencil":20, "Eraser":30})
B=pd.Series({"Pen":2, "Eraser":5, "Marker":8})
print("\nSeries A:\n",A)
print("\nSeries B:\n",B)
print("\nA + B:\n",A+B)
print("\nA.add(B, fill_value=0):\n",A.add(B,fill_value=0))


