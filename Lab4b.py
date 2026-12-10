import re

inventory = {
    "TFSS100": {
        "Name": "Transformers Studio Series 100",
        "Price": 5000.0,
        "Stock": 50,
        "Email": "sales@transformers.com",
    },
    "MLAF500": {
        "Name": "Marvel Legends Spider-Man",
        "Price": 10000.0,
        "Stock": 30,
        "Email": "support@marvel.com",
    },
}

SKU_PATTERN = r"^[A-Z]{4}\d{3}$"
EMAIL_PATTERN = r"^[\w\.-]+@[\w\.-]+\.\w+$"
PHONE_PATTERN = r"^\+?\d{2}-?\d{10}$"


def validate_input(prompt, pattern, field_name):
    while True:
        value = input(prompt).strip()

        if re.fullmatch(pattern, value):
            return value

        print(f"Invalid {field_name}! Please re-enter in the correct format.")


def add_product():
    print("\n--- Add New Validated Product ---")

    sku = validate_input(
        "Enter SKU (e.g., ANIM500): ",
        SKU_PATTERN,
        "SKU ID (4 letters + 3 numbers)"
    )

    if sku in inventory:
        print("[ERROR] Product SKU already exists!")
        return

    name = input("Enter Product Name: ").strip()

    email = validate_input(
        "Enter Supplier Email: ",
        EMAIL_PATTERN,
        "Email Address"
    )

    inventory[sku] = {
        "Name": name,
        "Price": 2500.0,
        "Stock": 20,
        "Email": email,
    }

    print(f"Product [{sku}] added successfully!")


def search_product_by_keyword():
    print("\n--- Search Inventory by Keyword ---")

    keyword = input("Enter search keyword/pattern: ").strip()

    found = False

    for sku, details in inventory.items():
        if re.search(keyword, details["Name"], re.IGNORECASE):
            print(
                f"Found Match -> [{sku}] {details['Name']} | "
                f"Contact: {details['Email']}"
            )
            found = True

    if not found:
        print("No products matched your search keyword.")


def extract_all_skus_and_emails():
    print("\n--- Extracting Inventory Identifiers ---")

    dataset_text = str(inventory)

    all_skus = re.findall(r"[A-Z]{4}\d{3}", dataset_text)
    all_domains = re.findall(r"@[\w\.-]+", dataset_text)

    print(f"Extracted SKUs: {all_skus}")
    print(f"Extracted Supplier Domains: {all_domains}")


def clean_product_names():
    print("\n--- Cleaning Product Descriptions ---")

    raw_title = input(
        "Enter dirty product title (e.g., 'Spider-Man   #100  (Deluxe!!!)'): "
    )

    cleaned = re.sub(r"[^\w\s-]", "", raw_title)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()

    print(f"Cleaned Title: '{cleaned}'")


def main():
    while True:
        print("\n" + "=" * 45)
        print("   PRODUCT SEARCH")
        print("=" * 45)
        print("1. Add Product")
        print("2. Search Product Name Pattern")
        print("3. Extract All SKUs & Domains")
        print("4. Clean Product Title")
        print("5. Validate Customer Phone Number")
        print("6. Exit")

        choice = input("\nSelect choice (1-6): ").strip()

        if choice == "1":
            add_product()

        elif choice == "2":
            search_product_by_keyword()

        elif choice == "3":
            extract_all_skus_and_emails()

        elif choice == "4":
            clean_product_names()

        elif choice == "5":
            validate_input(
                "Enter Phone Number (e.g., +91-9876543210): ",
                PHONE_PATTERN,
                "Phone Number",
            )
            print("Phone number validated successfully!")

        elif choice == "6":
            print("Exiting application. Goodbye!")
            break

        else:
            print("Invalid choice. Select between 1 and 6.")


if __name__ == "__main__":
    main()