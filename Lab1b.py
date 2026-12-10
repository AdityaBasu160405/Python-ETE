inventory={
	"TFSS100":{"Name":"Transformers Studio Series 100 Deluxe Class Bumblebee","Price":5000,"Category":"Action Figures","Stock":50},
	"MLAF500":{"Name":"Marvel Legends Maximum Series Spider-Man","Price":10000,"Category":"Action Figures","Stock":30},
	"DCTS900":{"Name":"Batman the White Knight Round Neck T-Shirt","Price":1500,"Sizes":["S","M","L","XL","XXL"],"Category":"Fashion","Stock":100}
	}

available_licenses={"Transformers","Marvel","DC"}
categories={"Action Figures","Fashion","Collectibles"}

orders=[("Transformers Studio Series 100 Deluxe Class Bumblebee",1),("Marvel Legends Maximum Series Spider-Man",1),("Batman the White Knight Round Neck T-Shirt",2)]

while True:
	print("1. View everything")
	print("2. Dictionary Operations")
	print("3. List/Tuple Operations")
	print("4. Set Operations")
	print("5. Exit")

	choice=input("\nSelect an operation(1-5):")

#View Everything

	if choice=="1":
		print("--Current Inventory--")
		for pid,info in inventory.items():
			print(f"{pid}:{info}")
		print("--Orders--")
		for index,order in enumerate(orders):
			print(f"{index}:{order}")
		print("--Sets--")
		print(f"Available licenses:{available_licenses}")
		print(f"Categories:{categories}")

#Dictionary Operations
	elif choice=="2":
		inventory["ANIM500"]={"Name":"SH Figuarts Son Goku","Price":15000,"Category":"Action Figures","Stock":5}
		for pid,info in inventory.items():
			print(f"{pid}:{info}")
		inventory.pop("MLAF500")
		for pid,info in inventory.items():
			print(f"{pid}:{info}")
		inventory.popitem()
		for pid,info in inventory.items():
			print(f"{pid}:{info}")

#List/Tuple Operations
	elif choice=="3":
		orders.append(("Sh Figuarts Son Goku",3))
		print(f"{orders}")
		orders.sort()
		print(orders)
		search_name="Transformers Studio Series 100 Deluxe Class Bumblebee"
		found=[order for order in orders if order[0]==search_name]
		print(f"{search_name}:{found}")

#Set Operations	
	elif choice=="4":
		categories.add("Statues")
		print(categories)
		categories.discard("Fashion")
		print(categories)
		new_licenses={"Anime","Marvel"}
		print(f"Union: {available_licenses | new_licenses}")
		print(f"Intersection: {available_licenses & new_licenses}")

#Exit
	elif choice=="5":
		print("Exiting program")
		break
	else:
		print("Inavlid Choice. Please select from 1-5")


	












