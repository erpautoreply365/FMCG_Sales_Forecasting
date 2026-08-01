import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load("sales_forecasting_model.pkl")

st.title("🛒 FMCG Sales Forecasting")
st.write("Enter the product details below:")

# Inputs
product_category = st.number_input("Product Category", min_value=0, value=0)
price = st.number_input("Price", value=50.0)
promotion = st.selectbox("Promotion", [0, 1])
store_location = st.number_input("Store Location", min_value=0, value=0)
weekday = st.number_input("Weekday (1-7)", min_value=1, max_value=7, value=1)
supplier_cost = st.number_input("Supplier Cost", value=30.0)
lead_time = st.number_input("Replenishment Lead Time", min_value=1, value=5)
stock_level = st.number_input("Stock Level", min_value=0, value=100)
month = st.number_input("Month", min_value=1, max_value=12, value=1)
day = st.number_input("Day", min_value=1, max_value=31, value=1)

# Prediction
if st.button("Predict Sales Volume"):
    data = pd.DataFrame([[product_category, price, promotion,
                          store_location, weekday,
                          supplier_cost, lead_time,
                          stock_level, month, day]],
                        columns=[
                            "Product_Category",
                            "Price",
                            "Promotion",
                            "Store_Location",
                            "Weekday",
                            "Supplier_Cost",
                            "Replenishment_Lead_Time",
                            "Stock_Level",
                            "Month",
                            "Day"
                        ])

    prediction = model.predict(data)

    st.success(f"📈 Predicted Sales Volume: {prediction[0]:.2f}")