#Demonstrating tuples, lists, dictionaries and sets using IP Merchandising

#Task A

license_information=("Cartoon Network","Ben 10","Warner Bros.") #tuple
print(f"License Info:{license_information}")
print(license_information[0])
#Tuples are immutable. Thus, add, delete and update operations are not possible on them directly 

merch_in_demand=["Marvel","DC","Anime","Ben 10","Avatar"] #list
print(f"Popular Merch in demand by the fans:{merch_in_demand}")
print(merch_in_demand[1])
merch_in_demand.append("GI Joe")
print(merch_in_demand)
merch_in_demand.insert(2,"Masters Of the Universe")
print(merch_in_demand)
merch_in_demand[1]="Image Comics"
print(merch_in_demand)
merch_in_demand.remove("Ben 10")
print(merch_in_demand)


merch_type={"Action Figures","T-Shirts","Shoes","Jackets","Backpacks/Bags"} #set
print(f"Merchandise Types:{merch_type}")
#There is no indexing in set thus, elements cannot be accessed via indexing. We use either a loop or 'in' keyword instead
print("Action Figures" in merch_type)
merch_type.add("Keychains")
print(merch_type)
#Sets are unordered so they cannot update specific items. We need to remove an item first, then add a new item.
merch_type.remove("T-Shirts")
merch_type.add("Shirts")
print(merch_type)
merch_type.remove("Shoes")
print(merch_type)

product={
	"PID":"TFSS003",
	"Name":"Tranformers Studio Series Voyager Class Optimus Prime",
	"Price":7000,
	"Stock":100,
	"Category":"Action Figures"
	}
print(f"Product Avaliable:{product}")
print(product.get("PID"))
print(product.get("Units Sold",0))
product["Popularity"]="high"
print(product)
product.update({"demand":"high"})
print(product)
product.pop("Stock")
print(product)
product.popitem()
print(product)
product.clear()
print(product)