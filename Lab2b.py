import Lab2b_Module as module

inventory = {
    "TFSS100": {
        "Name": "Transformers Studio Series 100 Deluxe Class Bumblebee",
        "Price": 5000,
        "Category": "Action Figures",
        "Stock": 50,
    },
    "MLAF500": {
        "Name": "Marvel Legends Maximum Series Spider-Man",
        "Price": 10000,
        "Category": "Action Figures",
        "Stock": 30,
    },
    "DCTS900": {
        "Name": "Batman the White Knight Round Neck T-Shirt",
        "Price": 1500,
        "Sizes": ["S", "M", "L", "XL", "XXL"],
        "Category": "Fashion",
        "Stock": 100,
    },
}

available_licenses = {"Transformers", "Marvel", "DC"}
categories = {"Action Figures", "Fashion", "Collectibles"}

orders = [
    ("Transformers Studio Series 100 Deluxe Class Bumblebee", 1),
    ("Marvel Legends Maximum Series Spider-Man", 1),
    ("Batman the White Knight Round Neck T-Shirt", 2),
]

while True:
    print("\n1. Display Inventory Report")
    print("2. Add New Item")
    print("3. Filter & Sort Products")
    print("4. Apply Category Discount")
    print("5. Exit")

    # Choice validation assigned to 'choice' variable
    choice = module.validate_choice(
        "\nSelect an operation (1-5): ", {"1", "2", "3", "4", "5"}
    )

    # Report
    if choice == "1":
        metrics = module.calculate_aggregates(
            inventory, price_key="Price", qty_key="Stock"
        )
        print(
            f"\nThe inventory currently contains {metrics['total_count']} unique product titles "
            f"totaling {metrics['total_units']} individual units, valued at a combined total of ₹{metrics['total_valuation']}."
        )
        module.report("Current Inventory Status", inventory)

    # Add new item
    elif choice == "2":
        pid = input("Enter PID: ").strip().upper()
        name = input("Enter Product Name: ").strip()
        price = module.validate_number("Enter Price: ", float, min_val=1)
        stock = module.validate_number("Enter Stock: ", int, min_val=0)

        inventory[pid] = {
            "Name": name,
            "Price": price,
            "Category": "Collectibles",
            "Stock": stock,
        }
        print(f"Item '{pid}' successfully added using validated inputs!")

    # Filter and sort
    elif choice == "3":
        category_matches = module.filter_dict_records(
            inventory, "Category", "Action Figures"
        )
        print(f"\nFiltered 'Action Figures' Count: {len(category_matches)}")

        sorted_inventory = module.sort_nested_dict(
            inventory, sort_key="Price", reverse=True
        )
        print("\nProducts Sorted by Price (High -> Low):")
        for pid, details in sorted_inventory:
            print(f" - {pid}: {details['Name']} (₹{details['Price']})")

    # Apply Category Discount
    elif choice == "4":
        discount = module.validate_number(
            "Enter discount % (e.g., 10 for 10% off): ", float, min_val=0
        )
        factor = 1.0 - (discount / 100.0)
        module.apply_factor_transformation(inventory, "Price", factor)
        print(f"\nApplied {discount}% discount across all inventory prices!")

    # Exit
    elif choice == "5":
        print("Exiting Data Management System.")
        break