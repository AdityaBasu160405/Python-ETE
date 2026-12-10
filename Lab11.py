import sqlite3
from datetime import datetime, date
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

DB_NAME = "cafe.db"

st.set_page_config(page_title="Smart Café Management System", layout="wide")


def get_connection():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    try:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS Menu (
                    item_id INTEGER PRIMARY KEY,
                    item_name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    price REAL NOT NULL,
                    stock INTEGER NOT NULL
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS Orders (
                    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_name TEXT NOT NULL,
                    order_date TEXT NOT NULL,
                    total_amount REAL NOT NULL,
                    discount REAL NOT NULL,
                    final_amount REAL NOT NULL,
                    status TEXT NOT NULL CHECK(status IN ('Completed', 'Cancelled'))
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS Order_Details (
                    detail_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    item_id INTEGER NOT NULL,
                    quantity INTEGER NOT NULL,
                    unit_price REAL NOT NULL,
                    subtotal REAL NOT NULL,
                    FOREIGN KEY (order_id) REFERENCES Orders(order_id),
                    FOREIGN KEY (item_id) REFERENCES Menu(item_id)
                )
            """)

            cur = conn.execute("SELECT COUNT(*) FROM Menu")
            if cur.fetchone()[0] == 0:
                initial_menu = [
                    (101, "Cappuccino", "Beverages", 120.0, 30),
                    (102, "Cold Coffee", "Beverages", 150.0, 25),
                    (103, "Veg Sandwich", "Snacks", 100.0, 20),
                    (104, "French Fries", "Snacks", 90.0, 35),
                    (105, "Chicken Burger", "Main Course", 180.0, 15),
                    (106, "White Sauce Pasta", "Main Course", 220.0, 20),
                    (107, "Chocolate Brownie", "Desserts", 130.0, 12),
                    (108, "Ice Cream", "Desserts", 80.0, 25),
                ]
                conn.executemany(
                    "INSERT INTO Menu (item_id, item_name, category, price, stock) VALUES (?, ?, ?, ?, ?)",
                    initial_menu,
                )
    except sqlite3.Error as e:
        st.error(f"Database initialization error: {e}")
    finally:
        conn.close()


def calculate_discount(total):
    if total >= 1500:
        rate = 0.15
    elif total >= 1000:
        rate = 0.10
    elif total >= 500:
        rate = 0.05
    else:
        rate = 0.0
    discount_amt = round(total * rate, 2)
    final_amt = round(total - discount_amt, 2)
    return rate, discount_amt, final_amt


def get_stock_status(stock):
    if stock == 0:
        return "Out of Stock"
    elif 1 <= stock <= 5:
        return "Critical Stock"
    elif 6 <= stock <= 10:
        return "Low Stock"
    return "Sufficient Stock"


init_db()

if "cart" not in st.session_state:
    st.session_state.cart = {}

st.sidebar.title("Smart Café System")
page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Manage Menu",
        "Place Order",
        "Order History",
        "Inventory Management",
        "Sales Reports",
    ],
)

# ---------------------------------------------------------
# PAGE 1: DASHBOARD (Task 7)
# ---------------------------------------------------------
if page == "Dashboard":
    st.title("Sales Analytics Dashboard")
    conn = get_connection()
    try:
        date_bounds = conn.execute(
            "SELECT MIN(substr(order_date, 1, 10)), MAX(substr(order_date, 1, 10)) FROM Orders"
        ).fetchone()
        min_d = (
            datetime.strptime(date_bounds[0], "%Y-%m-%d").date()
            if date_bounds[0]
            else date.today()
        )
        max_d = (
            datetime.strptime(date_bounds[1], "%Y-%m-%d").date()
            if date_bounds[1]
            else date.today()
        )

        col_d1, col_d2 = st.columns(2)
        start_date = col_d1.date_input("Start Date", value=min_d)
        end_date = col_d2.date_input("End Date", value=max_d)

        if start_date > end_date:
            st.warning("Start Date cannot be after End Date.")
        else:
            s_str = start_date.strftime("%Y-%m-%d")
            e_str = end_date.strftime("%Y-%m-%d")

            kpi_row = conn.execute(
                """
                SELECT 
                    COALESCE(SUM(final_amount), 0) AS net_revenue,
                    COUNT(order_id) AS completed_count,
                    COALESCE(AVG(final_amount), 0) AS avg_order_val
                FROM Orders
                WHERE status = 'Completed' AND substr(order_date, 1, 10) BETWEEN ? AND ?
                """,
                (s_str, e_str),
            ).fetchone()

            low_stock_count = conn.execute(
                "SELECT COUNT(*) FROM Menu WHERE stock BETWEEN 1 AND 10"
            ).fetchone()[0]

            k1, k2, k3, k4 = st.columns(4)
            k1.metric("Total Net Revenue", f"₹{kpi_row['net_revenue']:,.2f}")
            k2.metric("Completed Orders", kpi_row["completed_count"])
            k3.metric("Average Order Value", f"₹{kpi_row['avg_order_val']:,.2f}")
            k4.metric("Low/Critical Stock Items", low_stock_count)

            st.divider()

            c1, c2 = st.columns(2)

            # Bar chart: Gross sales by category (before discounts)
            cat_rows = conn.execute(
                """
                SELECT m.category, SUM(od.subtotal) AS gross_sales
                FROM Order_Details od
                JOIN Orders o ON od.order_id = o.order_id
                JOIN Menu m ON od.item_id = m.item_id
                WHERE o.status = 'Completed' AND substr(o.order_date, 1, 10) BETWEEN ? AND ?
                GROUP BY m.category
                """,
                (s_str, e_str),
            ).fetchall()

            with c1:
                st.subheader("Gross Sales by Category")
                if cat_rows:
                    df_cat = pd.DataFrame(cat_rows, columns=["Category", "Gross Sales"])
                    fig, ax = plt.subplots(figsize=(6, 4))
                    ax.bar(df_cat["Category"], df_cat["Gross Sales"], color="#2E86AB")
                    ax.set_ylabel("INR (₹)")
                    ax.set_title("Gross Sales by Category")
                    plt.xticks(rotation=15)
                    st.pyplot(fig)
                    plt.close(fig)
                else:
                    st.info("No completed sales data in selected date range.")

            # Pie chart: Completed vs Cancelled orders
            status_rows = conn.execute(
                """
                SELECT status, COUNT(*) AS cnt
                FROM Orders
                WHERE substr(order_date, 1, 10) BETWEEN ? AND ?
                GROUP BY status
                """,
                (s_str, e_str),
            ).fetchall()

            with c2:
                st.subheader("Order Status Distribution")
                if status_rows:
                    df_status = pd.DataFrame(status_rows, columns=["Status", "Count"])
                    fig, ax = plt.subplots(figsize=(6, 4))
                    colors = [
                        "#28A745" if s == "Completed" else "#DC3545"
                        for s in df_status["Status"]
                    ]
                    ax.pie(
                        df_status["Count"],
                        labels=df_status["Status"],
                        autopct="%1.1f%%",
                        colors=colors,
                        startangle=90,
                    )
                    ax.set_title("Completed vs Cancelled Orders")
                    st.pyplot(fig)
                    plt.close(fig)
                else:
                    st.info("No orders in selected date range.")

            c3, c4 = st.columns(2)

            # Line chart: Daily net sales
            daily_rows = conn.execute(
                """
                SELECT substr(order_date, 1, 10) AS day, SUM(final_amount) AS net_sales
                FROM Orders
                WHERE status = 'Completed' AND substr(order_date, 1, 10) BETWEEN ? AND ?
                GROUP BY day
                ORDER BY day
                """,
                (s_str, e_str),
            ).fetchall()

            with c3:
                st.subheader("Daily Net Sales Trend")
                if daily_rows:
                    df_daily = pd.DataFrame(daily_rows, columns=["Date", "Net Sales"])
                    fig, ax = plt.subplots(figsize=(6, 4))
                    ax.plot(
                        df_daily["Date"],
                        df_daily["Net Sales"],
                        marker="o",
                        color="#1B998B",
                        linewidth=2,
                    )
                    ax.set_ylabel("Net Sales (INR)")
                    ax.set_title("Daily Net Sales")
                    plt.xticks(rotation=30)
                    st.pyplot(fig)
                    plt.close(fig)
                else:
                    st.info("No daily sales trend available.")

            # Table: Top 5 best-selling food items by quantity
            top_rows = conn.execute(
                """
                SELECT m.item_name, m.category, SUM(od.quantity) AS total_qty, SUM(od.subtotal) AS total_rev
                FROM Order_Details od
                JOIN Orders o ON od.order_id = o.order_id
                JOIN Menu m ON od.item_id = m.item_id
                WHERE o.status = 'Completed' AND substr(o.order_date, 1, 10) BETWEEN ? AND ?
                GROUP BY m.item_id
                ORDER BY total_qty DESC
                LIMIT 5
                """,
                (s_str, e_str),
            ).fetchall()

            with c4:
                st.subheader("Top 5 Best-Selling Items")
                if top_rows:
                    df_top = pd.DataFrame(
                        top_rows,
                        columns=["Item Name", "Category", "Quantity Sold", "Gross Revenue (₹)"],
                    )
                    st.dataframe(df_top, use_container_width=True, hide_index=True)
                else:
                    st.info("No item sales recorded in selected range.")
    except sqlite3.Error as e:
        st.error(f"Database error loading dashboard: {e}")
    finally:
        conn.close()

# ---------------------------------------------------------
# PAGE 2: MANAGE MENU (Task 3)
# ---------------------------------------------------------
elif page == "Manage Menu":
    st.title("Menu Management (CRUD)")
    conn = get_connection()
    try:
        menu_rows = conn.execute("SELECT * FROM Menu ORDER BY item_id").fetchall()
        df_menu = pd.DataFrame(
            menu_rows, columns=["item_id", "item_name", "category", "price", "stock"]
        )
        df_menu.columns = ["Item ID", "Item Name", "Category", "Price (INR)", "Stock"]
        st.subheader("Current Menu")
        st.dataframe(df_menu, use_container_width=True, hide_index=True)

        tab1, tab2, tab3 = st.tabs(["Add Item", "Update Price & Stock", "Delete Item"])

        with tab1:
            with st.form("add_menu_form", clear_on_submit=True):
                new_id = st.number_input("Item ID", min_value=1, step=1)
                new_name = st.text_input("Item Name")
                new_cat = st.selectbox(
                    "Category", ["Beverages", "Snacks", "Main Course", "Desserts", "Other"]
                )
                new_price = st.number_input("Price (INR)", min_value=0.0, step=5.0)
                new_stock = st.number_input("Initial Stock", min_value=0, step=1)
                submitted = st.form_submit_button("Add Menu Item")

                if submitted:
                    if not new_name.strip():
                        st.error("Item name cannot be empty.")
                    elif new_price <= 0:
                        st.error("Price must be greater than 0.")
                    elif new_stock < 0:
                        st.error("Stock cannot be negative.")
                    else:
                        exists = conn.execute(
                            "SELECT 1 FROM Menu WHERE item_id = ?", (int(new_id),)
                        ).fetchone()
                        if exists:
                            st.error(f"Item ID {int(new_id)} already exists.")
                        else:
                            with conn:
                                conn.execute(
                                    "INSERT INTO Menu (item_id, item_name, category, price, stock) VALUES (?, ?, ?, ?, ?)",
                                    (
                                        int(new_id),
                                        new_name.strip(),
                                        new_cat,
                                        float(new_price),
                                        int(new_stock),
                                    ),
                                )
                            st.success(f"Added '{new_name.strip()}' to menu.")
                            st.rerun()

        with tab2:
            if menu_rows:
                item_options = {
                    f"{r['item_id']} - {r['item_name']}": r for r in menu_rows
                }
                selected_label = st.selectbox("Select Item to Update", list(item_options.keys()))
                selected_item = item_options[selected_label]

                with st.form("update_menu_form"):
                    upd_price = st.number_input(
                        "New Price (INR)",
                        min_value=0.01,
                        value=float(selected_item["price"]),
                        step=5.0,
                    )
                    upd_stock = st.number_input(
                        "New Stock Quantity",
                        min_value=0,
                        value=int(selected_item["stock"]),
                        step=1,
                    )
                    upd_submit = st.form_submit_button("Update Item")

                    if upd_submit:
                        if upd_price <= 0 or upd_stock < 0:
                            st.error("Price must be positive and stock cannot be negative.")
                        else:
                            with conn:
                                conn.execute(
                                    "UPDATE Menu SET price = ?, stock = ? WHERE item_id = ?",
                                    (float(upd_price), int(upd_stock), selected_item["item_id"]),
                                )
                            st.success("Menu item updated.")
                            st.rerun()

        with tab3:
            if menu_rows:
                del_options = {
                    f"{r['item_id']} - {r['item_name']}": r["item_id"] for r in menu_rows
                }
                del_label = st.selectbox("Select Item to Delete", list(del_options.keys()))
                del_id = del_options[del_label]

                if st.button("Delete Selected Item", type="primary"):
                    in_orders = conn.execute(
                        "SELECT COUNT(*) FROM Order_Details WHERE item_id = ?", (del_id,)
                    ).fetchone()[0]
                    if in_orders > 0:
                        st.error(
                            "Cannot delete this item because it has associated order history."
                        )
                    else:
                        with conn:
                            conn.execute("DELETE FROM Menu WHERE item_id = ?", (del_id,))
                        st.success("Item deleted successfully.")
                        st.rerun()
    except sqlite3.Error as e:
        st.error(f"Database error: {e}")
    finally:
        conn.close()

# ---------------------------------------------------------
# PAGE 3: PLACE ORDER (Task 4)
# ---------------------------------------------------------
elif page == "Place Order":
    st.title("Customer Order & Billing System")
    conn = get_connection()
    try:
        available_items = conn.execute(
            "SELECT * FROM Menu WHERE stock > 0 ORDER BY category, item_name"
        ).fetchall()

        col_left, col_right = st.columns([1.2, 1])

        with col_left:
            st.subheader("Select Items")
            if not available_items:
                st.warning("All menu items are currently out of stock.")
            else:
                item_map = {
                    f"{r['item_name']} (₹{r['price']:.2f} | Stock: {r['stock']})": r
                    for r in available_items
                }
                chosen_label = st.selectbox("Menu Item", list(item_map.keys()))
                chosen_item = item_map[chosen_label]

                already_in_cart = st.session_state.cart.get(chosen_item["item_id"], 0)
                max_addable = chosen_item["stock"] - already_in_cart

                if max_addable <= 0:
                    st.info("Maximum available stock for this item is already in the cart.")
                else:
                    qty = st.number_input(
                        "Quantity", min_value=1, max_value=max_addable, value=1, step=1
                    )
                    if st.button("Add to Cart"):
                        iid = chosen_item["item_id"]
                        st.session_state.cart[iid] = st.session_state.cart.get(iid, 0) + int(qty)
                        st.success(f"Added {qty} x {chosen_item['item_name']} to cart.")
                        st.rerun()

        with col_right:
            st.subheader("Current Cart & Bill Preview")
            customer_name = st.text_input("Customer Name")

            if not st.session_state.cart:
                st.info("Cart is empty.")
            else:
                cart_rows = []
                total_amount = 0.0
                valid_cart = True

                for iid, qty in list(st.session_state.cart.items()):
                    db_item = conn.execute(
                        "SELECT * FROM Menu WHERE item_id = ?", (iid,)
                    ).fetchone()
                    if not db_item or db_item["stock"] < qty:
                        st.error(
                            f"Insufficient stock for item ID {iid}. Please clear or adjust cart."
                        )
                        valid_cart = False
                        continue
                    sub = round(db_item["price"] * qty, 2)
                    total_amount += sub
                    cart_rows.append(
                        {
                            "item_id": iid,
                            "Item": db_item["item_name"],
                            "Quantity": qty,
                            "Unit Price (INR)": db_item["price"],
                            "Subtotal (INR)": sub,
                        }
                    )

                if cart_rows:
                    df_cart = pd.DataFrame(cart_rows)[
                        ["Item", "Quantity", "Subtotal (INR)"]
                    ]
                    st.dataframe(df_cart, use_container_width=True, hide_index=True)

                    rate, disc_amt, final_amt = calculate_discount(total_amount)
                    st.write(f"**Total:** ₹{total_amount:.2f}")
                    st.write(f"**Discount ({int(rate * 100)}%):** -₹{disc_amt:.2f}")
                    st.subheader(f"Final Payable Amount: ₹{final_amt:.2f}")

                    b1, b2 = st.columns(2)
                    if b1.button("Clear Cart"):
                        st.session_state.cart = {}
                        st.rerun()

                    if b2.button("Confirm & Place Order", type="primary", disabled=not valid_cart):
                        if not customer_name.strip():
                            st.error("Please enter the customer's name.")
                        else:
                            try:
                                conn.execute("BEGIN TRANSACTION")
                                order_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                                cur = conn.execute(
                                    """
                                    INSERT INTO Orders (customer_name, order_date, total_amount, discount, final_amount, status)
                                    VALUES (?, ?, ?, ?, ?, 'Completed')
                                    """,
                                    (
                                        customer_name.strip(),
                                        order_date,
                                        round(total_amount, 2),
                                        disc_amt,
                                        final_amt,
                                    ),
                                )
                                order_id = cur.lastrowid

                                for row in cart_rows:
                                    # Re-verify stock atomically inside transaction
                                    stk_check = conn.execute(
                                        "SELECT stock FROM Menu WHERE item_id = ?",
                                        (row["item_id"],),
                                    ).fetchone()
                                    if not stk_check or stk_check["stock"] < row["Quantity"]:
                                        raise ValueError(
                                            f"Insufficient stock for {row['Item']}."
                                        )

                                    conn.execute(
                                        """
                                        INSERT INTO Order_Details (order_id, item_id, quantity, unit_price, subtotal)
                                        VALUES (?, ?, ?, ?, ?)
                                        """,
                                        (
                                            order_id,
                                            row["item_id"],
                                            row["Quantity"],
                                            row["Unit Price (INR)"],
                                            row["Subtotal (INR)"],
                                        ),
                                    )
                                    conn.execute(
                                        "UPDATE Menu SET stock = stock - ? WHERE item_id = ?",
                                        (row["Quantity"], row["item_id"]),
                                    )

                                conn.commit()
                                st.session_state.cart = {}
                                st.success(
                                    f"Order #{order_id} confirmed for {customer_name.strip()}!"
                                )
                                st.rerun()
                            except (sqlite3.Error, ValueError) as tx_err:
                                conn.rollback()
                                st.error(f"Order failed and rolled back: {tx_err}")
    except sqlite3.Error as e:
        st.error(f"Database error: {e}")
    finally:
        conn.close()

# ---------------------------------------------------------
# PAGE 4: ORDER HISTORY & CANCELLATION (Task 5)
# ---------------------------------------------------------
elif page == "Order History":
    st.title("Order History & Cancellation")
    conn = get_connection()
    try:
        f1, f2, f3 = st.columns(3)
        search_cust = f1.text_input("Filter by Customer Name")
        use_date_filter = f2.checkbox("Filter by Order Date")
        filter_date = f2.date_input("Select Date", disabled=not use_date_filter)
        filter_status = f3.selectbox("Filter by Status", ["All", "Completed", "Cancelled"])

        query = "SELECT * FROM Orders WHERE 1=1"
        params = []

        if search_cust.strip():
            query += " AND customer_name LIKE ?"
            params.append(f"%{search_cust.strip()}%")
        if use_date_filter:
            query += " AND substr(order_date, 1, 10) = ?"
            params.append(filter_date.strftime("%Y-%m-%d"))
        if filter_status != "All":
            query += " AND status = ?"
            params.append(filter_status)

        query += " ORDER BY order_id DESC"
        orders = conn.execute(query, params).fetchall()

        if not orders:
            st.info("No matching orders found.")
        else:
            df_orders = pd.DataFrame(
                orders,
                columns=[
                    "Order ID",
                    "Customer Name",
                    "Order Date",
                    "Total (INR)",
                    "Discount (INR)",
                    "Final Amount (INR)",
                    "Status",
                ],
            )
            st.dataframe(df_orders, use_container_width=True, hide_index=True)

            st.divider()
            st.subheader("Inspect or Cancel Order")
            order_map = {
                f"Order #{o['order_id']} - {o['customer_name']} ({o['status']})": o
                for o in orders
            }
            sel_order_label = st.selectbox("Select Order", list(order_map.keys()))
            sel_order = order_map[sel_order_label]

            details = conn.execute(
                """
                SELECT m.item_name, od.quantity, od.unit_price, od.subtotal
                FROM Order_Details od
                JOIN Menu m ON od.item_id = m.item_id
                WHERE od.order_id = ?
                """,
                (sel_order["order_id"],),
            ).fetchall()

            df_details = pd.DataFrame(
                details,
                columns=["Item Name", "Quantity", "Unit Price (INR)", "Subtotal (INR)"],
            )
            st.dataframe(df_details, use_container_width=True, hide_index=True)

            if sel_order["status"] == "Completed":
                if st.button("Cancel This Order", type="primary"):
                    try:
                        conn.execute("BEGIN TRANSACTION")
                        curr = conn.execute(
                            "SELECT status FROM Orders WHERE order_id = ?",
                            (sel_order["order_id"],),
                        ).fetchone()
                        if not curr or curr["status"] == "Cancelled":
                            raise ValueError("Order is already cancelled.")

                        items_to_restore = conn.execute(
                            "SELECT item_id, quantity FROM Order_Details WHERE order_id = ?",
                            (sel_order["order_id"],),
                        ).fetchall()

                        for item in items_to_restore:
                            conn.execute(
                                "UPDATE Menu SET stock = stock + ? WHERE item_id = ?",
                                (item["quantity"], item["item_id"]),
                            )

                        conn.execute(
                            "UPDATE Orders SET status = 'Cancelled' WHERE order_id = ?",
                            (sel_order["order_id"],),
                        )
                        conn.commit()
                        st.success(
                            f"Order #{sel_order['order_id']} cancelled and stock restored."
                        )
                        st.rerun()
                    except (sqlite3.Error, ValueError) as cancel_err:
                        conn.rollback()
                        st.error(f"Cancellation failed: {cancel_err}")
            else:
                st.warning("This order has already been cancelled.")
    except sqlite3.Error as e:
        st.error(f"Database error: {e}")
    finally:
        conn.close()

# ---------------------------------------------------------
# PAGE 5: INVENTORY MANAGEMENT (Task 6)
# ---------------------------------------------------------
elif page == "Inventory Management":
    st.title("Inventory Management")
    conn = get_connection()
    try:
        items = conn.execute("SELECT * FROM Menu ORDER BY item_id").fetchall()
        data = []
        categories = set()
        for r in items:
            categories.add(r["category"])
            data.append(
                {
                    "Item ID": r["item_id"],
                    "Item Name": r["item_name"],
                    "Category": r["category"],
                    "Price (INR)": r["price"],
                    "Stock": r["stock"],
                    "Status": get_stock_status(r["stock"]),
                }
            )
        df_inv = pd.DataFrame(data)

        c1, c2 = st.columns(2)
        cat_filter = c1.selectbox(
            "Filter by Category", ["All"] + sorted(list(categories))
        )
        status_filter = c2.selectbox(
            "Filter by Stock Status",
            ["All", "Out of Stock", "Critical Stock", "Low Stock", "Sufficient Stock"],
        )

        if cat_filter != "All":
            df_inv = df_inv[df_inv["Category"] == cat_filter]
        if status_filter != "All":
            df_inv = df_inv[df_inv["Status"] == status_filter]

        def highlight_status(val):
            color_map = {
                "Out of Stock": "background-color: #f8d7da; color: #721c24; font-weight: bold;",
                "Critical Stock": "background-color: #ffe5d0; color: #8a3c00; font-weight: bold;",
                "Low Stock": "background-color: #fff3cd; color: #856404; font-weight: bold;",
                "Sufficient Stock": "background-color: #d4edda; color: #155724; font-weight: bold;",
            }
            return color_map.get(val, "")

        st.dataframe(
            df_inv.style.map(highlight_status, subset=["Status"]),
            use_container_width=True,
            hide_index=True,
        )

        st.divider()
        st.subheader("Restock Facility")
        if items:
            restock_map = {
                f"{r['item_id']} - {r['item_name']} (Current Stock: {r['stock']})": r[
                    "item_id"
                ]
                for r in items
            }
            with st.form("restock_form"):
                target_label = st.selectbox("Select Item to Restock", list(restock_map.keys()))
                add_qty = st.number_input("Quantity to Add", min_value=1, step=1)
                if st.form_submit_button("Restock Item"):
                    with conn:
                        conn.execute(
                            "UPDATE Menu SET stock = stock + ? WHERE item_id = ?",
                            (int(add_qty), restock_map[target_label]),
                        )
                    st.success("Stock updated successfully.")
                    st.rerun()
    except sqlite3.Error as e:
        st.error(f"Database error: {e}")
    finally:
        conn.close()

# ---------------------------------------------------------
# PAGE 6: SALES REPORTS (Task 8)
# ---------------------------------------------------------
elif page == "Sales Reports":
    st.title("Sales Reports & Export")
    conn = get_connection()
    try:
        report_rows = conn.execute(
            """
            SELECT 
                o.order_id,
                o.customer_name,
                o.order_date,
                o.status,
                m.item_name,
                m.category,
                od.quantity,
                od.unit_price,
                od.subtotal,
                o.total_amount AS order_gross_total,
                o.discount AS order_discount,
                o.final_amount AS order_final_amount
            FROM Orders o
            JOIN Order_Details od ON o.order_id = od.order_id
            JOIN Menu m ON od.item_id = m.item_id
            ORDER BY o.order_id DESC, od.detail_id ASC
            """
        ).fetchall()

        if not report_rows:
            st.info("No sales records available to export.")
        else:
            df_report = pd.DataFrame(
                report_rows,
                columns=[
                    "Order ID",
                    "Customer Name",
                    "Order Date",
                    "Order Status",
                    "Item Name",
                    "Category",
                    "Quantity",
                    "Unit Price (INR)",
                    "Item Subtotal (INR)",
                    "Order Gross Total (INR)",
                    "Order Discount (INR)",
                    "Order Final Amount (INR)",
                ],
            )
            st.dataframe(df_report, use_container_width=True, hide_index=True)

            csv_data = df_report.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="Download Sales Report (CSV)",
                data=csv_data,
                file_name=f"cafe_sales_report_{date.today().strftime('%Y%m%d')}.csv",
                mime="text/csv",
            )
    except sqlite3.Error as e:
        st.error(f"Error generating sales report: {e}")
    finally:
        conn.close()