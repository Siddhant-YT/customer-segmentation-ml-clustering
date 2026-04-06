from fastapi import FastAPI
import pandas as pd
import joblib

from database.db import get_connection, create_table
from utils.rfm import compute_rfm
from utils.preprocess import transform_rfm

app = FastAPI()

# Load model + scaler
kmeans = joblib.load("models/kmeans.pkl")
scaler = joblib.load("models/scaler.pkl")

# Create DB table
create_table()

# Mapping cluster → business meaning
cluster_map = {
    0: "High Value Customer",
    1: "Low Value / Churn Risk Customer",
    2: "Moderate Value Customer"
}

@app.post("/predict")
def predict(invoice_no: str, quantity: int, unit_price: float, invoice_date: str, customer_id: int):
    
    conn = get_connection()
    cursor = conn.cursor()
    
    # Insert new transaction
    cursor.execute("""
    INSERT INTO transactions (invoice_no, quantity, unit_price, invoice_date, customer_id)
    VALUES (?, ?, ?, ?, ?)
    """, (invoice_no, quantity, unit_price, invoice_date, customer_id))
    
    conn.commit()
    
    # Fetch all transactions
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    
    conn.close()
    
    # Create TotalPrice
    df['total_price'] = df['quantity'] * df['unit_price']
    
    # Compute RFM
    rfm = compute_rfm(df)
    
    # Get current customer row
    customer_rfm = rfm[rfm['customer_id'] == customer_id].iloc[0]
    
    # Preprocess
    scaled_data = transform_rfm(customer_rfm, scaler)
    
    # Predict
    cluster = int(kmeans.predict(scaled_data)[0])
    
    return {
        "cluster": cluster,
        "segment": cluster_map.get(cluster, "Unknown")
    }