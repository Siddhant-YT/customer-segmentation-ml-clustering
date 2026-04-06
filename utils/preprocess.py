import numpy as np

def transform_rfm(rfm_row, scaler):
    # Convert to array
    data = np.array([[rfm_row['Recency'], rfm_row['Frequency'], rfm_row['Monetary']]])
    
    # Log transform
    data_log = np.log1p(data)
    
    # Scaling
    data_scaled = scaler.transform(data_log)
    
    return data_scaled