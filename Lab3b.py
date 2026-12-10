from abc import ABC, abstractmethod


class AbstractProduct(ABC):
    def __init__(self, pid, name, price, stock):
        self.pid = pid
        self.name = name
        self._price = price
        self._stock = stock

    def get_price(self):
        return self._price

    def set_price(self, price):
        if price > 0:
            self._price = price

    def get_stock(self):
        return self._stock

    def set_stock(self, stock):
        if stock >= 0:
            self._stock = stock

    @abstractmethod
    def get_category(self):
        pass


class ActionFigure(AbstractProduct):
    def __init__(self, pid, name, price, stock, license_name):
        super().__init__(pid, name, price, stock)
        self.license_name = license_name

    def get_category(self):
        return "Action Figures"

    def get_sentence_summary(self):
        return (
            f"Action Figure [{self.pid}] '{self.name}' ({self.license_name} License) "
            f"costs ₹{self._price:.2f} with {self._stock} units available."
        )


class Apparel(AbstractProduct):
    def __init__(self, pid, name, price, stock, sizes):
        super().__init__(pid, name, price, stock)
        self.sizes = sizes

    def get_category(self):
        return "Fashion"

    def get_sentence_summary(self):
        sizes_str = ", ".join(self.sizes)
        return (
            f"Apparel Item [{self.pid}] '{self.name}' costs ₹{self._price:.2f} "
            f"with {self._stock} units available in sizes: [{sizes_str}]."
        )


class CollectibleStatue(AbstractProduct):
    def __init__(self, pid, name, price, stock, scale):
        super().__init__(pid, name, price, stock)
        self.scale = scale

    def get_category(self):
        return "Statues"

    def get_sentence_summary(self):
        return (
            f"Collectible Statue [{self.pid}] '{self.name}' ({self.scale} Scale) "
            f"costs ₹{self._price:.2f} with {self._stock} units available."
        )


class InventoryManager:
    def __init__(self):
        self.inventory = {}

    def add_product(self, product):
        if isinstance(product, AbstractProduct):
            self.inventory[product.pid] = product
            print(f"[ADDED] {product.name} to inventory.")

    def update_stock_and_price(self, pid, new_price, new_stock):
        if pid in self.inventory:
            p = self.inventory[pid]
            p.set_price(new_price)
            p.set_stock(new_stock)
            print(f"[UPDATED] PID {pid} successfully.")
        else:
            print("[ERROR] Product ID not found.")

    def display_report(self):
        print("\nINVENTORY SENTENCE REPORT")
        print("=" * 65)

        total_val = 0
        total_qty = 0

        for p in self.inventory.values():
            print(p.get_sentence_summary())
            total_val += p.get_price() * p.get_stock()
            total_qty += p.get_stock()

        print("-" * 65)
        print(
            f"SUMMARY: Total Titles: {len(self.inventory)} | "
            f"Total Units: {total_qty} | Total Worth: ₹{total_val:.2f}"
        )
        print("=" * 65)


def main():
    manager = InventoryManager()

    fig = ActionFigure(
        "TFSS100", "Transformers Bumblebee", 5000.0, 50, "Transformers"
    )

    shirt = Apparel(
        "DCTS900", "Batman T-Shirt", 1500.0, 100, ["M", "L", "XL"]
    )

    manager.add_product(fig)
    manager.add_product(shirt)

    statue = CollectibleStatue(
        "STAT999", "Iron Man Mark L", 25000.0, 5, "1/6"
    )

    manager.add_product(statue)

    manager.display_report()

    print("\nUpdating Batman T-Shirt stock and price...")
    manager.update_stock_and_price("DCTS900", 1200.0, 80)

    manager.display_report()


if __name__ == "__main__":
    main()