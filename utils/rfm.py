import pandas as pd

def compute_rfm(df):
    # Convert date column
    df['invoice_date'] = pd.to_datetime(df['invoice_date'])
    
    reference_date = df['invoice_date'].max() + pd.Timedelta(days=1)

    rfm = df.groupby('customer_id').agg({
        'invoice_date': lambda x: (reference_date - x.max()).days,
        'invoice_no': 'nunique',
        'total_price': 'sum'
    })

    rfm.columns = ['Recency', 'Frequency', 'Monetary']
    rfm.reset_index(inplace=True)

    return rfm