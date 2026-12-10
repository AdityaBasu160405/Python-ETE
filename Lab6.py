import pandas as pd
import numpy as np

# Q1. Dataset Creation and Structural Analysis
df = pd.read_csv("pop_culture_merchandise_data.csv")
print("Dataset dimensions:", df.shape)
print("\n--Attribute Data Types and Memory Usage--")
df.info()

print("\n--Numerical attributes and Descriptive Statistics--")
print(df.describe().T)

print("\n--Categorical attributes and Descriptive Statistics--")
print(df.describe(include=['object', 'str']).T)

num_cols = df.select_dtypes(include=np.number).columns.tolist()
cat_cols = df.select_dtypes(include=['object', 'str']).columns.tolist()
print(f"\nNumerical Attributes({len(num_cols)}):{num_cols}")
print(f"\nCategorical Attributes({len(cat_cols)}):{cat_cols}")

# Q2. Data Quality Assessment and Cleaning
print("\n[Before Cleaning]")
print("Missing values per column:\n", df.isnull().sum())
print("\nDuplicate records count:", df.duplicated().sum())

before_shape = df.shape
before_missing = df.isnull().sum().sum()
before_duplicates = df.duplicated().sum()

# Remove duplicate records
df = df.drop_duplicates()

# Correct inconsistent entries
df['Category'] = df["Category"].str.capitalize()
df['Units_In_Stock'] = df['Units_In_Stock'].apply(lambda x: abs(x) if pd.notnull(x) and x < 0 else x)
df['Restock_Date'] = pd.to_datetime(df["Restock_Date"], format="mixed", errors="coerce")

# Handle missing data using suitable methods
df['Unit_Price_INR'] = df['Unit_Price_INR'].fillna(df['Unit_Price_INR'].median())
df['Units_In_Stock'] = df['Units_In_Stock'].fillna(0)
df['Customer_Rating'] = df['Customer_Rating'].fillna(df['Customer_Rating'].mean())
df['Supplier'] = df['Supplier'].fillna("Unknown Supplier")
df['Restock_Date'] = df['Restock_Date'].fillna(pd.to_datetime("2025-01-01"))

print("\n[After Cleaning]")
print("Missing values per column:\n", df.isnull().sum())
print("\nDuplicate records count:", df.duplicated().sum())

print("\n-- Cleaning Comparison Summary --")
print(f"Dataset Shape: {before_shape} -> {df.shape}")
print(f"Total Missing Values: {before_missing} -> {df.isnull().sum().sum()}")
print(f"Total Duplicate Rows: {before_duplicates} -> {df.duplicated().sum()}")

# Q3. Advanced Indexing and Selection
df_indexed = df.set_index("Item_ID", drop=False)

# Label-based indexing using loc, at
print("\n--Label-based Indexing using loc--")
print(df_indexed.loc['POP-1005', ['Item_Name', 'Unit_Price_INR']])
print("\n--Label-based Indexing using at--")
print(df_indexed.at['POP-1005', 'Supplier'])

# Position-based indexing using iloc, iat
print("\n--Position-based Indexing using iloc--")
print(df_indexed.iloc[0:3, 0:4])
print("\n--Position-based Indexing using iat--")
print(df_indexed.iat[0, 2])

# Combined row and column selection
print("\n--Combined Row and Column Selection--")
print(df_indexed.loc[df_indexed['Customer_Rating'] > 4.5, ['Item_Name', 'Franchise', 'Customer_Rating']].head())

# Q4. Complex Conditional Filtering
# 1. High Price AND High Customer Rating
cond1 = (df['Unit_Price_INR'] > 1000) & (df['Customer_Rating'] >= 4.5)
print(f"1. High Price & Rating >= 4.5 count: {len(df[cond1])}")

# 2. Franchise is Marvel OR DC
cond2 = (df['Franchise'] == 'Marvel') | (df['Franchise'] == 'DC')
print(f"2. Marvel OR DC count: {len(df[cond2])}")

# 3. Category NOT in Apparel or Accessories using ~ and isin()
cond3 = ~df['Category'].isin(['Apparel', 'Accessories'])
print(f"3. NOT in (Apparel, Accessories) count: {len(df[cond3])}")

# 4. Multi-condition combination (AND, OR, NOT, isin, Numerical & Categorical)
cond4 = (df['Franchise'].isin(['Marvel', 'Star Wars'])) & (df['Units_In_Stock'] > 100) & ~(df['Category'] == 'Footwear')
print(f"4. Complex Combination Filtering count: {len(df[cond4])}")

# Q5. Mathematical Operations and Data Transformations
df['Total_Revenue_INR'] = df['Unit_Price_INR'] * df['Units_Sold']
df['Inventory_Value_INR'] = df['Unit_Price_INR'] * df['Units_In_Stock']
df['Sell_Through_Rate'] = (df['Units_Sold'] / (df['Units_Sold'] + df['Units_In_Stock'])).round(4)

df['Log_Total_Revenue'] = np.log1p(df['Total_Revenue_INR']).round(4)
df['Stock_Status'] = np.where(df['Units_In_Stock'] < 50, 'Reorder Required', 'Sufficient Stock')

print("\n-- Calculated & Transformed Columns --")
print(df[['Item_ID', 'Total_Revenue_INR', 'Inventory_Value_INR', 'Sell_Through_Rate', 'Log_Total_Revenue', 'Stock_Status']].head())

# Q6. Index Alignment and DataFrame Operations
sample_items = df['Item_ID'].sample(25, random_state=42).values
df_supplier_costs = pd.DataFrame({
    'Item_ID': sample_items,
    'Estimated_Supplier_Cost': np.random.uniform(50.0, 1500.0, 25).round(2)
}).set_index('Item_ID')

df_main_indexed = df.set_index('Item_ID')

df_main_indexed['Estimated_Supplier_Cost'] = df_supplier_costs['Estimated_Supplier_Cost']
df_main_indexed['Unit_Profit_Margin'] = df_main_indexed['Unit_Price_INR'] - df_main_indexed['Estimated_Supplier_Cost']

unmatched_count = df_main_indexed['Unit_Profit_Margin'].isnull().sum()
print(f"\nItems matched with second DataFrame: {df_main_indexed['Estimated_Supplier_Cost'].notnull().sum()}")
print(f"Unmatched items handled (NaNs): {unmatched_count}")
print("\nSample Aligned Profit Margin Table:")
print(df_main_indexed[['Unit_Price_INR', 'Estimated_Supplier_Cost', 'Unit_Profit_Margin']].dropna().head())

# Q7. Grouping and Multi-level Aggregation
grouped = df.groupby(['Franchise', 'Category']).agg(
    Total_Revenue=('Total_Revenue_INR', 'sum'),
    Average_Rating=('Customer_Rating', 'mean'),
    Item_Count=('Item_ID', 'count'),
    Max_Units_Sold=('Units_Sold', 'max')
).reset_index()

print("\nGrouped Aggregation Sample:")
print(grouped.head())

highest_avg_rev_group = grouped.loc[grouped['Total_Revenue'].idxmax()]
print(f"\nGroup with Highest Total Revenue:")
print(dict(highest_avg_rev_group))

# Q8. Sorting, Ranking, and Data Segmentation
sorted_df = df.sort_values(by=['Franchise', 'Total_Revenue_INR'], ascending=[True, False])

df['Revenue_Rank'] = df['Total_Revenue_INR'].rank(ascending=False, method='dense').astype(int)
df['Performance_Segment'] = pd.qcut(df['Total_Revenue_INR'], q=3, labels=['Low', 'Medium', 'High'])

print("\n-- Sorted, Ranked, and Segmented Data Sample --")
print(df[['Item_ID', 'Franchise', 'Total_Revenue_INR', 'Revenue_Rank', 'Performance_Segment']].head(10))

# Q9. Time-Based Data Analysis
df['Restock_Month'] = df['Restock_Date'].dt.month
df['Restock_Year'] = df['Restock_Date'].dt.year

monthly_agg = df.groupby(['Restock_Year', 'Restock_Month'])['Total_Revenue_INR'].agg(['sum', 'mean', 'count']).reset_index()
monthly_agg.rename(columns={'sum': 'Monthly_Total_Revenue'}, inplace=True)

print("\nMonthly Aggregation Sample:")
print(monthly_agg.head())

peak_month_row = monthly_agg.loc[monthly_agg['Monthly_Total_Revenue'].idxmax()]
print(f"\nMonth with Highest Aggregated Total Revenue: Year {int(peak_month_row['Restock_Year'])}, Month {int(peak_month_row['Restock_Month'])} (Revenue: INR {peak_month_row['Monthly_Total_Revenue']:,.2f})")

# Q10. Analytical Report Generation
summary_report = pd.DataFrame({
    'Metric': [
        'Total Unique Items Analyzed',
        'Total Revenue Generated (INR)',
        'Average Customer Rating',
        'Top Performing Franchise by Revenue',
        'Items Requiring Immediate Reorder'
    ],
    'Value': [
        len(df),
        f"INR {df['Total_Revenue_INR'].sum():,.2f}",
        f"{df['Customer_Rating'].mean():.2f} / 5.0",
        df.groupby('Franchise')['Total_Revenue_INR'].sum().idxmax(),
        len(df[df['Stock_Status'] == 'Reorder Required'])
    ]
})

print("\n--- Final Analytical Summary Report ---")
print(summary_report)

# Export cleaned dataset and summary report
df.to_csv("pop_culture_merchandise_cleaned.csv", index=False)
summary_report.to_csv("pop_culture_merchandise_summary.csv", index=False)

print("\nFiles successfully exported:")
print("1. pop_culture_merchandise_cleaned.csv")
print("2. pop_culture_merchandise_summary.csv")