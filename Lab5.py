import numpy as np

def display_menu():
    print("\n" + "="*50)
    print("POP-CULTURE MERCHANDISE STORE")
    print("="*50)
    print(" 1. Inventory")
    print(" 2. Merch Ratings")
    print(" 3. Transactions")
    print(" 4. Order Metrics")
    print(" 5. Comparison operations")
    print(" 6. Index")
    print(" 7. Sorting")
    print(" 8. Merch details")
    print(" 9. Batch Operations")
    print("10. Stock Status")
    print(" 0. Exit")
    print("="*50)

def menu_inventory():
    print("\n--- 1. Inventory (Array Creation & Manipulation) ---")
    # 1D Array: Prices of featured pop-culture items in Rupees
    prices_1d = np.array([1499.0, 3999.0, 1150.0, 6999.0, 2299.0])
    print(f"1D Array (Item Prices in ₹): {prices_1d}")

    # 2D Array: Warehouse stock matrix across 3 locations
    stock_2d = np.array([
        [45, 12, 30, 85],
        [20, 50, 15, 60],
        [10, 5,  40, 90]
    ])
    print(f"2D Array (Warehouse Stock Matrix):\n{stock_2d}")

    # Reshaping & Attributes
    flat_sales = np.arange(1, 13)
    monthly_sales_matrix = flat_sales.reshape(3, 4)
    print(f"Reshaped 3x4 Monthly Sales Matrix:\n{monthly_sales_matrix}")
    
    print("\n[Attributes of Monthly Sales Matrix]:")
    print(f" - Shape: {monthly_sales_matrix.shape}")
    print(f" - Dimensions (ndim): {monthly_sales_matrix.ndim}")
    print(f" - Data Type (dtype): {monthly_sales_matrix.dtype}")
    print(f" - Total Elements (size): {monthly_sales_matrix.size}")

def menu_merch_ratings():
    print("\n--- 2. Merch Ratings (Indexing and Slicing) ---")
    ratings = np.array([
        [4.8, 4.5, 4.7],
        [3.9, 4.1, 4.0],
        [4.9, 4.8, 5.0],
        [4.2, 3.8, 4.3]
    ])
    print(f"Merchandise Ratings Matrix:\n{ratings}")
    print(f"Rating of Item 0 on Platform 1: {ratings[0, 1]}")
    print(f"All ratings for Item 2 (Row 2): {ratings[2, :]}")
    print(f"Ratings on ComicStore (Col 2): {ratings[:, 2]}")
    print(f"Sliced Sub-matrix (First 2 items, first 2 platforms):\n{ratings[:2, :2]}")

def menu_transactions():
    print("\n--- 3. Transactions (User Input & Computations) ---")
    base_prices = np.array([1500.0, 3000.0, 4500.0, 7500.0])
    print(f"Base Prices of Items (₹): {base_prices}")
    
    try:
        user_qty = float(input("Enter purchase quantity multiplier for transaction calculation: "))
    except ValueError:
        user_qty = 2.0
        print("Invalid input! Defaulting quantity multiplier to 2.0.")

    # Broadcasting & Arithmetic using user input
    transaction_totals = base_prices * user_qty
    print(f"Calculated Transaction Subtotals (Base Price x {user_qty}): {transaction_totals} ₹")

    # Universal Functions
    sqrt_prices = np.sqrt(base_prices)
    print(f"Square root scaling of prices (ufunc): {np.round(sqrt_prices, 2)}")

def menu_order_metrics():
    print("\n--- 4. Order Metrics (Aggregations) ---")
    daily_orders = np.array([12, 45, 23, 67, 34, 89, 56])
    print(f"Daily Merch Orders (Last 7 days): {daily_orders}")
    print(f"Total Orders (sum): {np.sum(daily_orders)}")
    print(f"Average Orders (mean): {np.mean(daily_orders):.2f}")
    print(f"Median Orders (median): {np.median(daily_orders)}")
    print(f"Lowest Orders (min): {np.min(daily_orders)}")
    print(f"Highest Orders (max): {np.max(daily_orders)}")
    print(f"Standard Deviation (std): {np.std(daily_orders):.2f}")
    print(f"Variance (var): {np.var(daily_orders):.2f}")

def menu_comparison_operations():
    print("\n--- 5. Comparison Operations (Boolean Masks) ---")
    item_prices = np.array([1200.0, 3500.0, 9500.0, 1999.0, 799.0, 5999.0])
    print(f"All Item Prices (₹): {item_prices}")
    
    try:
        threshold = float(input("Enter price threshold to filter premium items (e.g., 3000): "))
    except ValueError:
        threshold = 3000.0
        print("Invalid input! Defaulting threshold to ₹3000.0.")

    expensive_mask = item_prices > threshold
    print(f"Boolean Mask (Price > ₹{threshold}): {expensive_mask}")
    print(f"Filtered Premium Items: {item_prices[expensive_mask]}")

def menu_index():
    print("\n--- 6. Index (Fancy Indexing) ---")
    inventory_ids = np.array([101, 102, 103, 104, 105, 106, 107])
    unit_costs = np.array([999.0, 1750.0, 3500.0, 600.0, 2750.0, 1199.0, 4250.0])
    print(f"Inventory IDs: {inventory_ids}")
    print(f"Unit Costs (₹): {unit_costs}")

    selected_indices = np.array([0, 2, 4, 6])
    print(f"Selected Indices: {selected_indices}")
    print(f"Selected Item IDs: {inventory_ids[selected_indices]}")
    print(f"Selected Item Costs (₹): {unit_costs[selected_indices]}")

def menu_sorting():
    print("\n--- 7. Sorting ---")
    popularity_scores = np.array([88, 45, 99, 12, 73, 60])
    print(f"Original Popularity Scores: {popularity_scores}")
    print(f"Sorted (Ascending): {np.sort(popularity_scores)}")
    print(f"Sorted (Descending): {np.sort(popularity_scores)[::-1]}")

def menu_merch_details():
    print("\n--- 8. Merch Details (Structured Arrays) ---")
    merch_dtype = np.dtype([
        ('name', 'U20'),
        ('category', 'U15'),
        ('price', 'f4'),
        ('stock', 'i4')
    ])

    merch_records = np.array([
        ('Grogu Plush', 'Toys', 1999.00, 50),
        ('Spider-Man Hoodie', 'Apparel', 4499.00, 15),
        ('Batarang Replica', 'Collectibles', 9999.00, 5),
        ('Anime Coffee Mug', 'Accessories', 1150.00, 120)
    ], dtype=merch_dtype)

    print("Structured Array Records:")
    for row in merch_records:
        print(f" - {row['name']} [{row['category']}]: ₹{row['price']}, Stock: {row['stock']}")

    print(f"\nExtracted Prices Field (₹): {merch_records['price']}")

def menu_batch_operations():
    print("\n--- 9. Batch Operations (Combining, Stacking, Splitting) ---")
    batch_a = np.array([100, 200, 300])
    batch_b = np.array([400, 500, 600])
    print(f"Batch A: {batch_a}")
    print(f"Batch B: {batch_b}")

    combined = np.concatenate([batch_a, batch_b])
    print(f"Concatenated Batches: {combined}")

    v_stacked = np.vstack([batch_a, batch_b])
    print(f"Vertically Stacked:\n{v_stacked}")

    split_array = np.array([50, 100, 150, 200, 250, 300])
    print(f"Original Array to Split: {split_array}")
    sub_arrays = np.array_split(split_array, 3)
    print(f"Split into 3 sub-arrays: {sub_arrays}")

def menu_stock_status():
    print("\n--- 10. Stock Status (Conditional Operations) ---")
    stock_levels = np.array([8, 45, 12, 150, 3, 25])
    print(f"Current Stock Levels: {stock_levels}")

    restock_status = np.where(stock_levels < 15, 'URGENT RESTOCK', 'OK')
    print("Stock Status Report:")
    for stock, status in zip(stock_levels, restock_status):
        print(f" - Stock: {stock:<4} -> Status: {status}")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice (0-10): ").strip()
        
        if choice == '1':
            menu_inventory()
        elif choice == '2':
            menu_merch_ratings()
        elif choice == '3':
            menu_transactions()
        elif choice == '4':
            menu_order_metrics()
        elif choice == '5':
            menu_comparison_operations()
        elif choice == '6':
            menu_index()
        elif choice == '7':
            menu_sorting()
        elif choice == '8':
            menu_merch_details()
        elif choice == '9':
            menu_batch_operations()
        elif choice == '10':
            menu_stock_status()
        elif choice == '0':
            print("\nExiting Pop-Culture Merchandise Store. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please enter a number between 0 and 10.")
        
        input("\nPress Enter to return to the menu...")

if __name__ == "__main__":
    main()