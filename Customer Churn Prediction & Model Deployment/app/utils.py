import pandas as pd
import os

print("Current working directory:", os.getcwd())

def load_data():
    # FULL ABSOLUTE PATH TO YOUR CSV FILE
    data_path = r"E:\Projects\Data Scientist\Customer Churn Prediction & Model Deployment\data\telecom_clean.csv"

    print("Looking for file at:", data_path)

    try:
        df = pd.read_csv(data_path)   # ← FIXED: using read_csv instead of read_excel
        return df

    except Exception as e:
        print("Error loading file:", e)
        raise
