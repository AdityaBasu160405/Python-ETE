import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import datetime
import sqlite3

# Create a sample SQLite database
def create_sample_db():
    conn = sqlite3.connect('sample.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY,
            date TEXT,
            product TEXT,
            amount REAL
        )
    ''')
    c.execute('''
        INSERT INTO sales (date, product, amount) VALUES
        ('2023-01-01', 'Laptop', 999.99),
        ('2023-01-02', 'Phone', 499.99),
        ('2023-01-03', 'Tablet', 299.99),
        ('2023-01-04', 'Laptop', 1299.99),
        ('2023-01-05', 'Phone', 399.99)
    ''')
    conn.commit()
    conn.close()

# Load data from the database
def load_data():
    conn = sqlite3.connect('sample.db')
    df = pd.read_sql_query('SELECT * FROM sales', conn)
    conn.close()
    return df

# Main Streamlit app
def main():
    st.title("Sample Streamlit Dashboard")
    st.header("Data Visualization")

    # Load data
    df = load_data()

    # Display data
    st.write("### Data from the Database:")
    st.write(df.head())

    # Plot data
    st.header("### Data Visualization")
    st.line_chart(df.set_index('date')['amount'])

    # Display some statistics
    st.header("### Statistics")
    st.write(f"Total sales: {df['amount'].sum():.2f}")
    st.write(f"Average sales: {df['amount'].mean():.2f}")

    # Display a simple chart using matplotlib
    fig, ax = plt.subplots()
    df.plot(ax=ax, kind='line')
    st.pyplot(fig)

    # Display some basic calculations
    st.header("### Basic Calculations")
    st.write(f"Total sales: {df['amount'].sum():.2f}")
    st.write(f"Average sales: {df['amount'].mean():.2f}")

if __name__ == '__main__':
    main()