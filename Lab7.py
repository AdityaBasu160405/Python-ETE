import pandas as pd
import numpy as np
import re

# Task 1: Python Data Structures and Functions
# a. Read the CSV file and store the records using an appropriate Python data structure.
df = pd.read_csv('Retail_Orders_Python_Integrated_Lab (1).csv')
records = df.to_dict(orient='records')

# b. Create a set containing the unique product categories.
cat_col = next((c for c in df.columns if 'category' in c.lower()), 'Category')
unique_categories = {
    row[cat_col] for row in records 
    if pd.notna(row.get(cat_col)) and str(row.get(cat_col)).strip() != ''
}
print("--- Task 1 ---")
print(f"Total records loaded: {len(records)}")
print(f"Unique Product Categories: {unique_categories}\n")

# c. Write a function to calculate the final bill amount using quantity, unit price, and discount.
def calculate_final_bill(quantity, unit_price, discount=0.0):
    gross_amount = quantity * unit_price
    discount_amount = gross_amount * (discount / 100.0) if discount > 1 else gross_amount * discount
    return round(gross_amount - discount_amount, 2)


# Task 2: Object-Oriented Programming, Exception Handling and Regular Expressions
print("--- Task 2 ---")

# a. Create a class Order and subclass DiscountedOrder.
# b. Implement exception handling for invalid quantity or price values.
class InvalidOrderDataError(Exception):
    pass

class Order:
    def __init__(self, order_id, quantity, unit_price):
        self.order_id = order_id
        self.quantity = self._validate_positive_number(quantity, "Quantity")
        self.unit_price = self._validate_positive_number(unit_price, "Unit Price")

    @staticmethod
    def _validate_positive_number(value, field_name):
        try:
            num = float(value)
        except (ValueError, TypeError):
            raise InvalidOrderDataError(f"{field_name} ('{value}') is not a valid number.")
        if np.isnan(num) or num <= 0:
            raise InvalidOrderDataError(f"{field_name} ({num}) must be greater than zero.")
        return num

    def calculate_total(self):
        return round(self.quantity * self.unit_price, 2)

class DiscountedOrder(Order):
    def __init__(self, order_id, quantity, unit_price, discount_percent=0.0):
        super().__init__(order_id, quantity, unit_price)
        try:
            disc = float(discount_percent) if pd.notna(discount_percent) else 0.0
            if disc < 0 or disc > 100:
                raise InvalidOrderDataError(f"Discount ({disc}%) must be between 0 and 100.")
            self.discount_percent = disc
        except (ValueError, TypeError):
            raise InvalidOrderDataError(f"Invalid discount value: '{discount_percent}'")

    def calculate_total(self):
        base_total = super().calculate_total()
        discount_factor = (self.discount_percent / 100.0) if self.discount_percent > 1 else self.discount_percent
        return round(base_total * (1 - discount_factor), 2)

valid_order_objects = []
invalid_order_logs = []

id_col = next((c for c in df.columns if 'order' in c.lower() and 'id' in c.lower()), df.columns[0])
qty_col = next((c for c in df.columns if 'qty' in c.lower() or 'quantity' in c.lower()), 'Quantity')
price_col = next((c for c in df.columns if 'price' in c.lower()), 'Unit_Price')
disc_col = next((c for c in df.columns if 'discount' in c.lower()), None)
email_col = next((c for c in df.columns if 'email' in c.lower()), None)

for row in records:
    oid = row.get(id_col, 'Unknown')
    qty = row.get(qty_col)
    price = row.get(price_col)
    disc = row.get(disc_col, 0) if disc_col else 0

    try:
        if pd.notna(disc) and float(disc) > 0:
            order_obj = DiscountedOrder(oid, qty, price, disc)
        else:
            order_obj = Order(oid, qty, price)
        valid_order_objects.append(order_obj)
    except (InvalidOrderDataError, ValueError, TypeError) as e:
        invalid_order_logs.append((oid, str(e)))

print(f"Valid orders instantiated: {len(valid_order_objects)}")
print(f"Invalid orders caught: {len(invalid_order_logs)}")
for err in invalid_order_logs[:5]:
    print(f"  - Order {err[0]}: {err[1]}")

# c. Use regular expressions to identify invalid customer email addresses.
email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
invalid_emails = []

if email_col:
    for row in records:
        email = str(row.get(email_col, '')).strip()
        if not email or email.lower() == 'nan' or not email_pattern.match(email):
            invalid_emails.append((row.get(id_col), email))

print(f"Invalid email addresses found: {len(invalid_emails)}")
for item in invalid_emails[:5]:
    print(f"  - Order {item[0]}: '{item[1]}'")
print()


# Task 3: NumPy Operations
print("--- Task 3 ---")
valid_amounts = np.array([obj.calculate_total() for obj in valid_order_objects], dtype=float)

if len(valid_amounts) > 0:
    # a. Calculate the mean, maximum, and minimum of valid order amounts.
    print(f"Mean Order Amount: ₹{np.mean(valid_amounts):,.2f}")
    print(f"Maximum Order Amount: ₹{np.max(valid_amounts):,.2f}")
    print(f"Minimum Order Amount: ₹{np.min(valid_amounts):,.2f}")

    # b. Use Boolean masking to identify orders with amounts greater than ₹3,000.
    high_value_orders = valid_amounts[valid_amounts > 3000]
    print(f"Orders > ₹3,000 count: {len(high_value_orders)}")
    print(f"Sample Orders > ₹3,000: {high_value_orders[:10]}")

    # c. Sort order amounts in descending order and display the top five.
    top_five_amounts = np.sort(valid_amounts)[::-1][:5]
    print(f"Top 5 Order Amounts (Descending): {top_five_amounts}\n")


# Task 4: Pandas Data Analysis
print("--- Task 4 ---")
# a. Load the CSV file and display the first five records, column names, and dataset information.
df_clean = pd.read_csv('Retail_Orders_Python_Integrated_Lab (1).csv')
print("First 5 Records:")
print(df_clean.head(), "\n")
print("Column Names:", df_clean.columns.tolist(), "\n")
print("Dataset Info:")
df_clean.info()
print()

# b. Identify missing values and duplicate records. Apply appropriate cleaning operations.
print("Missing values before cleaning:\n", df_clean.isnull().sum(), "\n")
print(f"Duplicate rows before cleaning: {df_clean.duplicated().sum()}")

df_clean = df_clean.drop_duplicates()
df_clean = df_clean.drop_duplicates(subset=[id_col], keep='first')

df_clean[qty_col] = pd.to_numeric(df_clean[qty_col], errors='coerce')
df_clean[price_col] = pd.to_numeric(df_clean[price_col], errors='coerce')

if disc_col:
    df_clean[disc_col] = pd.to_numeric(df_clean[disc_col], errors='coerce').fillna(0.0)
else:
    df_clean['Discount'] = 0.0
    disc_col = 'Discount'

df_clean = df_clean.dropna(subset=[qty_col, price_col])
df_clean = df_clean[(df_clean[qty_col] > 0) & (df_clean[price_col] > 0)]

status_col = next((c for c in df_clean.columns if 'status' in c.lower()), None)
region_col = next((c for c in df_clean.columns if 'region' in c.lower() or 'city' in c.lower()), None)

df_clean[cat_col] = df_clean[cat_col].fillna('Uncategorized')
if region_col:
    df_clean[region_col] = df_clean[region_col].fillna('Unknown')
if status_col:
    df_clean[status_col] = df_clean[status_col].fillna('Pending')

# c. Create a new column final_amount and calculate the bill amount for each valid order.
df_clean['final_amount'] = df_clean.apply(
    lambda r: calculate_final_bill(r[qty_col], r[price_col], r[disc_col]), axis=1
)

# d. Use groupby() to calculate total completed sales for each product category.
if status_col:
    completed_df = df_clean[df_clean[status_col].str.strip().str.lower() == 'completed']
else:
    completed_df = df_clean

category_sales = completed_df.groupby(cat_col)['final_amount'].sum().sort_values(ascending=False)
print("\nTotal Completed Sales by Product Category:")
print(category_sales, "\n")


# Task 5: Sales Report Generation
print("         SALES SUMMARY REPORT             ")

# a. Total number of unique orders.
total_unique_orders = df_clean[id_col].nunique()

# b. Total completed sales revenue.
total_completed_revenue = completed_df['final_amount'].sum()

# c. Product category with the highest completed sales.
top_category = category_sales.idxmax() if not category_sales.empty else "N/A"
top_category_val = category_sales.max() if not category_sales.empty else 0.0

# d. Region with the highest completed sales.
if region_col and not completed_df.empty:
    region_sales = completed_df.groupby(region_col)['final_amount'].sum().sort_values(ascending=False)
    top_region = region_sales.idxmax()
    top_region_val = region_sales.max()
else:
    top_region, top_region_val = "N/A", 0.0

print(f"a. Total Unique Orders           : {total_unique_orders}")
print(f"b. Total Completed Sales Revenue : ₹{total_completed_revenue:,.2f}")
print(f"c. Top Product Category          : {top_category} (₹{top_category_val:,.2f})")
print(f"d. Top Performing Region         : {top_region} (₹{top_region_val:,.2f})")

# e. Export the cleaned dataset to cleaned_retail_orders.csv
output_filename = 'cleaned_retail_orders.csv'
df_clean.to_csv(output_filename, index=False)
print(f"e. Cleaned dataset exported to   : '{output_filename}'")