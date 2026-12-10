def get_items(inventory):
	print(inventory.items())

def set_operations(categories):
	categories.add("Statues")
	print(categories)
	categories.discard("Fashion")
	print(categories)

def display_variables(inventory, orders, available_licenses, categories):
	print(inventory)
	print(orders)
	print(available_licenses)
	print(categories)

def dictionary_operations(inventory):
	inventory["ANIM500"]={"Name":"SH Figuarts Son Goku","Price":15000,"Category":"Action Figures","Stock":5}
	for pid,info in inventory.items():
		print(f"{pid}:{info}")
	inventory.pop("MLAF500")
	for pid,info in inventory.items():
		print(f"{pid}:{info}")
	inventory.popitem()
	for pid,info in inventory.items():
		print(f"{pid}:{info}")

def list_tuples_operations(orders):
	orders.append(("Sh Figuarts Son Goku",3))
	print(f"{orders}")
	orders.sort()
	print(orders)
	search_name="Transformers Studio Series 100 Deluxe Class Bumblebee"
	found=[order for order in orders if order[0]==search_name]
	print(f"{search_name}:{found}")
