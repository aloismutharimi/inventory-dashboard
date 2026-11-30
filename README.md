# Interactive Inventory Dashboard

A client-ready, mobile-responsive inventory management dashboard built with Streamlit. This app is designed for a non-technical business owner (e.g., a shopkeeper or distributor) who needs to monitor stock levels, identify items below reorder points, and track sales velocity.

## Features
- **Real-time Filtering:** Filter by product category (Dry Goods, Perishables, etc.) and toggle to view only items below reorder level.
- **Visual Alerts:** Low-stock items are highlighted in **red** on the main chart.
- **3 Business Charts:**
  1. Current Stock vs Reorder Level (with red alerts).
  2. 30-Day Sales Velocity (Horizontal Bar).
  3. Days Until Stockout (Colored by urgency: Red < 7 days, Orange < 14 days).
- **Non-Technical Descriptions:** Every chart has a plain-English description.

## How to Run Locally
1. Install requirements: 
    ```bash
    python -m pip install streamlit pandas matplotlib
    ```
2. Run the app: 
    ```bash
    python -m streamlit run app.py
    ```

## Live Demo
Click to open [Inventory Dashboard](https://inventory-dashboard1.streamlit.app/) live demo on Streamlit.

## 💰 Commercial Value & Pricing Note

**What is the value of this dashboard?**
This tool replaces a manual daily stock check. It instantly shows the shop owner which products are about to run out, preventing lost sales due to stockouts.

**Setup Fee: KES 25,000 (One-time)**
Includes customizing the dashboard for the client's specific product list, deploying to Streamlit Cloud, and a 30-minute training session.

**Monthly Maintenance: KES 1,000 / month**
Covers keeping the app live on Streamlit Cloud, updating the product list, and adjusting the reorder thresholds as the business grows.

## Project Structure
```text
inventory-dashboard/
├── setup_inventory.py       # Generates the sample CSV
├── inventory_data.csv       # Sample data for 20 products
├── app.py                   # The Streamlit dashboard
├── requirements.txt         # Deployment dependencies
└── README.md