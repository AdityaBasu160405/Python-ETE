import os
import sqlite3

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st


# Keep the database in the same folder as this Python file.
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample.db")


# Create the sample SQLite database and insert sample data only once.
def create_sample_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            product TEXT,
            amount REAL
        )
    """)

    # Prevent duplicate sample records whenever Streamlit reruns the app.
    c.execute("SELECT COUNT(*) FROM sales")
    row_count = c.fetchone()[0]

    if row_count == 0:
        c.executemany("""
            INSERT INTO sales (date, product, amount)
            VALUES (?, ?, ?)
        """, [
            ("2023-01-01", "Laptop", 999.99),
            ("2023-01-02", "Phone", 499.99),
            ("2023-01-03", "Tablet", 299.99),
            ("2023-01-04", "Laptop", 1299.99),
            ("2023-01-05", "Phone", 399.99),
        ])

    conn.commit()
    conn.close()


# Load data from the database.
def load_data():
    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query("SELECT * FROM sales", conn)
    finally:
        conn.close()

    return df


# Main Streamlit app.
def main():
    # IMPORTANT: Create the database/table before trying to read from it.
    create_sample_db()

    st.title("Sample Streamlit Dashboard")

    df = load_data()

    st.subheader("Data from the Database")
    st.dataframe(df)

    st.subheader("Sales Visualization")
    st.line_chart(df.set_index("date")["amount"])

    st.subheader("Statistics")
    st.write(f"Total sales: {df['amount'].sum():.2f}")
    st.write(f"Average sales: {df['amount'].mean():.2f}")

    # Matplotlib chart: plot only the sales amount, not the ID column.
    fig, ax = plt.subplots()
    df.plot(x="date", y="amount", kind="line", marker="o", ax=ax)
    ax.set_xlabel("Date")
    ax.set_ylabel("Sales Amount")
    ax.set_title("Sales Over Time")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


if __name__ == "__main__":
    main()
