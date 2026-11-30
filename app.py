import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# --- Page Config ---
st.set_page_config(page_title="Inventory Dashboard", page_icon="📦", layout="wide")

# --- Sidebar Filters ---
st.sidebar.header("Filters")

# --- Load Data ---
@st.cache_data
def load_data():
    df = pd.read_csv("inventory_data.csv")
    
    # Add a Category column based on product names for better filtering
    def get_category(name):
        if "Sugar" in name or "Rice" in name or "Flour" in name or "Maize" in name:
            return "Dry Goods"
        elif "Oil" in name or "Milk" in name or "Bread" in name or "Juice" in name:
            return "Perishables"
        elif "Soap" in name or "Detergent" in name or "Toothpaste" in name:
            return "Toiletries"
        elif "Soda" in name or "Water" in name:
            return "Beverages"
        else:
            return "Other"
            
    df["category"] = df["product_name"].apply(get_category)
    return df

df = load_data()

# Filter 1: Category
categories = ["All Categories"] + sorted(df["category"].unique().tolist())
selected_category = st.sidebar.selectbox("Select Category", categories)

# Filter 2: Toggle for low stock only
show_low_stock = st.sidebar.checkbox("Show only items below reorder level")

# Apply filters
filtered_df = df.copy()
if selected_category != "All Categories":
    filtered_df = filtered_df[filtered_df["category"] == selected_category]
if show_low_stock:
    filtered_df = filtered_df[filtered_df["current_stock"] <= filtered_df["reorder_level"]]

# --- Main Header ---
st.title("Inventory Dashboard")
st.markdown("""
**Welcome to your Inventory Dashboard.** 
This tool provides a real-time overview of your stock levels. Use the sidebar to filter by category or view only items that need reordering. 
Items highlighted in **red** are below the reorder level and need immediate attention.
""")

# --- Top Metrics ---
if filtered_df.empty:
    st.warning("No products match the current filters.")
else:
    low_stock_count = len(df[df["current_stock"] <= df["reorder_level"]])
    total_value = (filtered_df["current_stock"] * 500).sum() # Assuming 500 KES avg cost
    st.metric("Total Products Displayed", len(filtered_df))
    st.metric("Items Below Reorder Level (All Categories)", low_stock_count)

# --- Chart 1: Stock vs Reorder Level (Bar Chart) ---
st.subheader("1. Current Stock vs Reorder Level")
fig1, ax1 = plt.subplots(figsize=(10, 5))
x = np.arange(len(filtered_df))
width = 0.35

# Create bars
bars1 = ax1.bar(x - width/2, filtered_df["current_stock"], width, label="Current Stock", color="#2E75B6")
bars2 = ax1.bar(x + width/2, filtered_df["reorder_level"], width, label="Reorder Level", color="#FFA500")

# Highlight low stock bars in RED
for i, bar in enumerate(bars1):
    if filtered_df.iloc[i]["current_stock"] <= filtered_df.iloc[i]["reorder_level"]:
        bar.set_color("#FF0000")

ax1.set_ylabel("Units")
ax1.set_title("Stock Levels vs Reorder Points")
ax1.set_xticks(x)
ax1.set_xticklabels(filtered_df["product_name"], rotation=45, ha="right")
ax1.legend()
plt.tight_layout()
st.pyplot(fig1)

# --- Chart 2: Sales Velocity (Horizontal Bar) ---
st.subheader("2. 30-Day Sales Velocity (Units per Day)")
fig2, ax2 = plt.subplots(figsize=(10, 5))
sorted_velocity = filtered_df.sort_values("daily_sales_velocity", ascending=True)
ax2.barh(sorted_velocity["product_name"], sorted_velocity["daily_sales_velocity"], color="#4CAF50")
ax2.set_xlabel("Units Sold per Day")
plt.tight_layout()
st.pyplot(fig2)

# --- Chart 3: Days Until Stockout (Bar Chart) ---
st.subheader("3. Days Until Stockout (At Current Velocity)")
fig3, ax3 = plt.subplots(figsize=(10, 5))
sorted_days = filtered_df.sort_values("days_until_stockout", ascending=True)
colors = ["#FF0000" if d < 7 else "#FFA500" if d < 14 else "#2E75B6" for d in sorted_days["days_until_stockout"]]
ax3.bar(sorted_days["product_name"], sorted_days["days_until_stockout"], color=colors)
ax3.set_ylabel("Days")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
st.pyplot(fig3)

# --- Raw Data ---
with st.expander("View Raw Data"):
    st.dataframe(filtered_df)