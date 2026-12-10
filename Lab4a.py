class InsufficientStockError(Exception):
    def __init__(self, item_name, requested, available):
        self.item_name = item_name
        self.requested = requested
        self.available = available

        message = (
            f"Insufficient Stock for '{item_name}'! "
            f"Requested: {requested}, Available: {available}."
        )
        super().__init__(message)


inventory = {
    "TFSS100": {
        "Name": "Transformers Studio Series 100",
        "Price": 5000.0,
        "Stock": 50,
    },
    "MLAF500": {
        "Name": "Marvel Legends Spider-Man",
        "Price": 10000.0,
        "Stock": 30,
    },
    "DCTS900": {
        "Name": "Batman White Knight T-Shirt",
        "Price": 1500.0,
        "Stock": 100,
    },
}

sku_list = ["TFSS100", "MLAF500", "DCTS900"]


def get_valid_positive_number(prompt, num_type=float):
    while True:
        try:
            val = num_type(input(prompt).strip())

            if val <= 0:
                raise ValueError("Number must be greater than zero.")

        except ValueError as e:
            print(f"[INPUT ERROR] Invalid entry: {e}. Please try again.")

        else:
            return val

        finally:
            print("--- Input Validation Attempt Complete ---")


def process_order(sku, quantity):
    try:
        item = inventory[sku]

        if quantity > item["Stock"]:
            raise InsufficientStockError(
                item["Name"], quantity, item["Stock"]
            )

        item["Stock"] -= quantity
        total_cost = item["Price"] * quantity

        print(
            f"\n[SUCCESS] Sold {quantity} unit(s) of "
            f"'{item['Name']}' for ₹{total_cost:.2f}."
        )

    except KeyError:
        print(f"\n[KEY ERROR] Product ID '{sku}' does not exist in inventory.")

    except InsufficientStockError as e:
        print(f"\n[STOCK ERROR] {e}")


def calculate_discount_per_unit(total_discount, quantity):
    try:
        discount_per_unit = total_discount / quantity
        print(f"Discount Per Unit: ₹{discount_per_unit:.2f}")

    except ZeroDivisionError:
        print(
            "\n[DIVISION ERROR] Cannot calculate unit discount for 0 quantity!"
        )

    except TypeError:
        print(
            "\n[TYPE ERROR] Calculation failed because parameters are not numbers."
        )


def view_item_by_index(index_str):
    try:
        idx = int(index_str)
        sku = sku_list[idx]
        item = inventory[sku]

        print(
            f"\nItem at Index {idx}: [{sku}] "
            f"{item['Name']} (Stock: {item['Stock']})"
        )

    except ValueError:
        print(
            "\n[VALUE ERROR] Index must be an integer (e.g., 0, 1, 2)."
        )

    except IndexError:
        print(
            f"\n[INDEX ERROR] Index {index_str} is out of bounds! "
            f"Valid range: 0 to {len(sku_list) - 1}."
        )


def main():
    while True:
        print("\n" + "=" * 50)
        print("  MERCHANDISE MANAGEMENT - EXCEPTION HANDLING DEMO")
        print("=" * 50)
        print("1. Display Inventory")
        print("2. Add Stock (Demonstrates try / except / else / finally / raise)")
        print("3. Process Order (Demonstrates KeyError & Custom Exception)")
        print("4. Quick Unit Discount Math (Demonstrates ZeroDivisionError)")
        print("5. Lookup Item by List Index (Demonstrates IndexError)")
        print("6. Exit")

        choice = input("\nSelect Choice (1-6): ")

        if choice == "1":
            print("\n--- Current Inventory ---")

            for pid, details in inventory.items():
                print(
                    f"[{pid}] {details['Name']} | "
                    f"Price: ₹{details['Price']} | "
                    f"Stock: {details['Stock']}"
                )

        elif choice == "2":
            sku = input("\nEnter PID to restock: ").strip().upper()

            if sku in inventory:
                added_stock = get_valid_positive_number(
                    "Enter quantity to add: ", int
                )

                inventory[sku]["Stock"] += added_stock

                print(
                    f"[SUCCESS] Updated '{inventory[sku]['Name']}' "
                    f"Stock to {inventory[sku]['Stock']}."
                )

            else:
                print("[ERROR] Product ID not found.")

        elif choice == "3":
            sku = input("\nEnter PID to purchase: ").strip().upper()
            qty = get_valid_positive_number("Enter quantity to buy: ", int)

            process_order(sku, qty)

        elif choice == "4":
            disc = get_valid_positive_number(
                "Enter Total Discount (₹): ", float
            )

            qty_input = input(
                "Enter Quantity (type 0 to test ZeroDivisionError): "
            ).strip()

            if qty_input.isdigit():
                calculate_discount_per_unit(disc, int(qty_input))

            else:
                print("[ERROR] Quantity must be a valid integer.")

        elif choice == "5":
            print(f"\nAvailable List Indexes: 0 to {len(sku_list) - 1}")

            idx_input = input("Enter list index number: ").strip()

            view_item_by_index(idx_input)

        elif choice == "6":
            print("\nExiting program safely. Goodbye!")
            break

        else:
            print("\n[INVALID CHOICE] Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()