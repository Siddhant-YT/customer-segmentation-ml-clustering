import streamlit as st
import requests

st.title("Customer Segmentation System")

st.write("""
This application performs customer segmentation using RFM analysis and clustering.

Steps:
1. Transaction data is stored in database
2. RFM features are computed
3. Data is transformed and scaled
4. Model assigns customer segment
""")

# Input fields
invoice_no = st.text_input("Invoice Number")
quantity = st.number_input("Quantity", min_value=1)
unit_price = st.number_input("Unit Price", min_value=0.0)
invoice_date = st.text_input("Invoice Date (YYYY-MM-DD)")
customer_id = st.number_input("Customer ID", min_value=1)

if st.button("Predict Customer Segment"):
    
    url = "http://127.0.0.1:8000/predict"
    
    payload = {
        "invoice_no": invoice_no,
        "quantity": quantity,
        "unit_price": unit_price,
        "invoice_date": invoice_date,
        "customer_id": customer_id
    }
    
    response = requests.post(url, params=payload)
    
    if response.status_code == 200:
        result = response.json()
        
        st.subheader("Prediction Result")
        st.write(f"Segment: {result['segment']}")
        st.write(f"Cluster ID: {result['cluster']}")
    else:
        st.error("Error in prediction")