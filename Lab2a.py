import Lab2a_Module as module

inventory={
	"TFSS100":{"Name":"Transformers Studio Series 100 Deluxe Class Bumblebee","Price":5000,"Category":"Action Figures","Stock":50},
	"MLAF500":{"Name":"Marvel Legends Maximum Series Spider-Man","Price":10000,"Category":"Action Figures","Stock":30},
	"DCTS900":{"Name":"Batman the White Knight Round Neck T-Shirt","Price":1500,"Sizes":["S","M","L","XL","XXL"],"Category":"Fashion","Stock":100}
	}

available_licenses={"Transformers","Marvel","DC"}
categories={"Action Figures","Fashion","Collectibles"}

orders=[("Transformers Studio Series 100 Deluxe Class Bumblebee",1),("Marvel Legends Maximum Series Spider-Man",1),("Batman the White Knight Round Neck T-Shirt",2)]

otpt1=module.get_items(inventory)
print(otpt1)

otpt2=module.set_operations(categories)
print(otpt2)

otpt3=module.display_variables(inventory, orders, available_licenses, categories)
print(otpt3)

otpt4=module.dictionary_operations(inventory)
print(otpt4)

otpt5=module.list_tuples_operations(orders)
print(otpt5)
