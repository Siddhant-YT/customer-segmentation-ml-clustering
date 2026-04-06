# Customer Segmentation using Clustering 

## Overview

This project implements an end-to-end customer segmentation system using unsupervised machine learning techniques. The goal is to group customers based on their purchasing behavior to enable better business decision-making such as targeted marketing, customer retention, and value-based segmentation.

The system follows a production-oriented approach with clear separation between data processing, model inference, API layer, and user interface.

---

## Business Problem

The business has a large volume of transactional data but lacks visibility into different customer segments. Without segmentation, it becomes difficult to:

- Identify high-value customers  
- Detect churn-risk customers  
- Design targeted marketing campaigns  

---

## Machine Learning Problem Statement

Given transactional data of customers, the objective is to perform customer segmentation using unsupervised learning techniques. The approach involves transforming transaction-level data into customer-level RFM features and applying clustering algorithms such as K-Means and DBSCAN. The model performance is evaluated using internal metrics like Silhouette Score and business interpretability of clusters.

---

## Key Features

- End-to-end ML pipeline (raw data → clustering → inference)
- RFM-based feature engineering
- Data preprocessing (log transformation + scaling)
- Multiple clustering algorithms (K-Means, DBSCAN)
- API-based inference using FastAPI
- Streamlit UI for interaction
- SQLite database for storing customer transactions
- Production-style modular project structure

---

## Project Structure
```
customer_segmentation_project/
│
├── app/
│ └── app.py # Streamlit UI
│
├── api/
│ └── main.py # FastAPI backend
│
├── models/
│ ├── kmeans.pkl # Trained K-Means model
│ └── scaler.pkl # Scaler used in preprocessing
│
├── database/
│ └── db.py # SQLite database connection
│
├── utils/
│ ├── rfm.py # RFM feature computation
│ └── preprocess.py # Data preprocessing utilities
│
├── online_retail_clustering_end_to_end_notebook.ipynb
├── requirements.txt
└── README.md
```

---

## Dataset Description

The dataset contains transactional data from an online retail business.

### Key Features:
- InvoiceNo → Transaction identifier  
- Quantity → Number of items purchased  
- UnitPrice → Price per item  
- InvoiceDate → Date of transaction  
- CustomerID → Unique customer identifier  
- Country → Customer location  

Each row represents a product-level transaction.

---

## Data Processing Pipeline

### 1. Data Cleaning
- Removed missing CustomerID values  
- Removed cancelled transactions (InvoiceNo starting with 'C')  
- Removed negative and zero values  

### 2. Feature Engineering (RFM)
- Recency → Days since last purchase  
- Frequency → Number of unique invoices  
- Monetary → Total spend  

### 3. Data Preprocessing
- Log transformation to reduce skewness  
- Standard scaling for clustering  

---

## Model Building

### K-Means Clustering
- Optimal number of clusters selected using Elbow Method  
- Evaluated using Silhouette Score  
- Used as the primary segmentation model  

### DBSCAN
- Used for comparison  
- Helps identify noise and outliers  
- Demonstrates density-based clustering approach  

---

## Inference Pipeline (Core Logic)

The model does not directly take RFM values from the user. Instead, RFM is computed dynamically from transaction data.

### Step-by-step Flow:

1. User provides transaction details:
   - Invoice Number  
   - Quantity  
   - Unit Price  
   - Invoice Date  
   - Customer ID  

2. Transaction is stored in SQLite database  

3. System retrieves all transactions for the given customer  

4. RFM features are computed:
   - Recency = current date - last purchase date  
   - Frequency = number of unique invoices  
   - Monetary = total spending  

5. Preprocessing is applied:
   - Log transformation  
   - Scaling using trained scaler  

6. K-Means model predicts cluster  

7. Cluster is mapped to business segment:
   - High Value Customer  
   - Moderate Value Customer  
   - Low Value / Churn Risk Customer  

---

## Database Usage

SQLite is used as a lightweight database for storing transaction data.

- Each new transaction is inserted into the database  
- Customer history is preserved  
- RFM features are recomputed dynamically  

### Why this is important:

- Predictions are based on full customer history  
- Customer segmentation evolves over time  
- Reflects real-world system behavior  

---

## API (FastAPI)

- Endpoint: `/predict`  
- Accepts transaction-level input  
- Performs complete pipeline:
  - Store → RFM → Preprocess → Predict  

### Output:
- Cluster ID  
- Customer segment (business-friendly label)  

---

## Streamlit UI

- Simple interface to input transaction details  
- Calls FastAPI endpoint  
- Displays:
  - Customer segment (e.g., High Value, Moderate, Churn Risk)  
  - Cluster ID  

---

## How to Run

### 1. Install dependencies
pip install -r requirements.txt


### 2. Start FastAPI server
uvicorn api.main:app --reload


### 3. Run Streamlit application
streamlit run app/app.py


---

## Key Insights

- Customer segmentation is dynamic and changes with new transactions  
- RFM features effectively capture customer behavior  
- High-value customers can be identified and targeted  
- Clustering helps uncover hidden patterns in data  


---

## Conclusion

This project demonstrates a complete machine learning lifecycle:

- Data understanding and preprocessing  
- Feature engineering using RFM  
- Model building using clustering algorithms  
- Evaluation using internal metrics  
- Production-ready inference pipeline  
- API and UI integration  
