class Product:
    total_products_created = 0

    def __init__(self, pid, name, price, stock, category):
        self.pid = pid
        self.name = name
        self._price = price
        self._stock = stock
        self.category = category

        Product.total_products_created += 1

    def get_price(self):
        return self._price

    def set_price(self, new_price):
        if new_price > 0:
            self._price = new_price
            return True
        return False

    def get_stock(self):
        return self._stock

    def set_stock(self, new_stock):
        if new_stock >= 0:
            self._stock = new_stock
            return True
        return False

    def get_details_sentence(self):
        return (
            f"Item {self.pid} is '{self.name}', categorized under {self.category}. "
            f"It is priced at Rs{self._price:.2f} with {self._stock} units remaining in stock."
        )

    @classmethod
    def get_total_created_count(cls):
        return cls.total_products_created


class ActionFigure(Product):

    def __init__(self, pid, name, price, stock, license_name):
        super().__init__(pid, name, price, stock, category="Action Figures")
        self.license_name = license_name

    def get_details_sentence(self):
        return (
            f"Action Figure [{self.pid}] '{self.name}' ({self.license_name} License) "
            f"costs Rs{self._price:.2f} with {self._stock} units left in stock."
        )


class Apparel(Product):

    def __init__(self, pid, name, price, stock, sizes):
        super().__init__(pid, name, price, stock, category="Apparel")
        self.sizes = sizes

    def get_details_sentence(self):
        sizes_str = ",".join(self.sizes)
        return (
            f"Apparel Item [{self.pid}] '{self.name}' costs Rs{self._price:.2f} "
            f"with {self._stock} units left. Available sizes [{sizes_str}]."
        )


class InventoryManager:

    def __init__(self):
        self.inventory = {}

    def add_product(self, product_obj):
        self.inventory[product_obj.pid] = product_obj
        print(f"\n[SUCCESS] Added '{product_obj.name}' to inventory.")

    def search_product(self, pid):
        if pid in self.inventory:
            return self.inventory[pid]
        return None

    def update_product(self, pid, new_price, new_stock):
        product = self.search_product(pid)

        if product:
            p_valid = product.set_price(new_price)
            s_valid = product.set_stock(new_stock)

            if p_valid and s_valid:
                print(f"\n[SUCCESS] Updated item {pid} details.")
            else:
                print("\n[ERROR] Update failed due to invalid price or stock values.")
        else:
            print("\n[ERROR] Product ID not found.")

    def delete_product(self, pid):
        if pid in self.inventory:
            removed = self.inventory.pop(pid)
            print(f"\n[SUCCESS] Deleted product '{removed.name}' from inventory.")
        else:
            print("\n[ERROR] Product ID not found.")

    def generate_sentence_report(self):
        print("\n" + "=" * 65)
        print("INVENTORY SENTENCE REPORT")
        print("=" * 65)

        if not self.inventory:
            print("No items currently available in inventory")
            return

        total_value = 0
        total_units = 0

        for product in self.inventory.values():
            print(product.get_details_sentence())
            total_value += product.get_price() * product.get_stock()
            total_units += product.get_stock()

        print("-" * 65)
        print(
            f"SUMMARY: Total Unique Titles: {len(self.inventory)} | "
            f"Total Units: {total_units} | Total Worth: Rs{total_value:.2f}"
        )
        print("=" * 65)


def get_valid_number(prompt, is_float=False):
    while True:
        val_str = input(prompt)
        check_str = val_str.replace(".", "", 1) if is_float else val_str

        if check_str.isdigit():
            val = float(val_str) if is_float else int(val_str)

            if val >= 0:
                return val

        print("Invalid input! Please enter a non-negative number!")


def main():
    manager = InventoryManager()

    manager.add_product(
        ActionFigure(
            "TFSS009",
            "Transformers Studio Series 09 Optimus Prime",
            8000.0,
            10,
            "Transformers"
        )
    )

    manager.add_product(
        ActionFigure(
            "MLAF300",
            "Marvel Legends Maximum Series Deadpool",
            9000.0,
            5,
            "Marvel"
        )
    )

    manager.add_product(
        Apparel(
            "DCTS900",
            "Superman Jacket",
            2000.0,
            100,
            ["S", "M", "L", "XL", "XXL"]
        )
    )

    while True:
        print("\n" + "=" * 45)
        print("   MERCHANDISE MANAGEMENT SYSTEM (OOP)")
        print("=" * 45)
        print("1. Display Inventory Sentence Report")
        print("2. Add New Product (Action Figure / Apparel)")
        print("3. Search Product by ID")
        print("4. Update Price & Stock")
        print("5. Delete Product")
        print("6. Exit")

        choice = input("\nEnter choice (1-6): ")

        if choice == "1":
            manager.generate_sentence_report()

        elif choice == "2":
            print("\nSelect Product Type:")
            print("a. Action Figure")
            print("b. Apparel")

            ptype = input("Choice (a/b): ")

            pid = input("Enter PID (e.g., ANIM500): ").strip().upper()

            if manager.search_product(pid):
                print("\n[ERROR] Product ID already exists!")
                continue

            name = input("Enter Name: ")
            price = get_valid_number("Enter Price (₹): ", is_float=True)
            stock = get_valid_number("Enter Stock: ", is_float=False)

            if ptype == "a":
                license_name = input("Enter License Name: ")
                new_item = ActionFigure(pid, name, price, stock, license_name)
                manager.add_product(new_item)

            elif ptype == "b":
                sizes_raw = input("Enter sizes (space separated): ")
                sizes = sizes_raw.split() if sizes_raw else ["Free Size"]
                new_item = Apparel(pid, name, price, stock, sizes)
                manager.add_product(new_item)

            else:
                print("\n[ERROR] Invalid product type selection.")

        elif choice == "3":
            pid = input("\nEnter PID to search: ").strip().upper()
            product = manager.search_product(pid)

            if product:
                print(f"\n[FOUND] {product.get_details_sentence()}")
            else:
                print("\n[ERROR] Product not found.")

        elif choice == "4":
            pid = input("\nEnter PID to update: ").strip().upper()

            if manager.search_product(pid):
                new_price = get_valid_number("Enter New Price: ", is_float=True)
                new_stock = get_valid_number("Enter New Stock: ", is_float=False)
                manager.update_product(pid, new_price, new_stock)
            else:
                print("\n[ERROR] Product not found.")

        elif choice == "5":
            pid = input("Enter PID to delete: ").strip().upper()
            manager.delete_product(pid)

        elif choice == "6":
            print(
                f"\nTotal Product Instances Instantiated: "
                f"{Product.get_total_created_count()}"
            )
            print("Exiting application. Goodbye!")
            break

        else:
            print("\nInvalid choice. Select between 1 and 6.")


if __name__ == "__main__":
    main()

