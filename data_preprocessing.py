import pandas as pd
import os

def load_and_clean_data(file1="Unemployment in India.csv", file2="Unemployment_Rate_upto_11_2020.csv"):
    if not os.path.exists(file1) or not os.path.exists(file2):
        raise FileNotFoundError("❌ Missing datasets in root directory!")
    
    df1 = pd.read_csv("C:\\Users\\pc\\OneDrive\\سطح المكتب\\Unemployment Analysis\\Unemployment in India.csv").dropna()
    df1.columns = df1.columns.str.strip()
    df1['Date'] = pd.to_datetime(df1['Date'].str.strip(), format='%d-%m-%Y')
    df1['Month'] = df1['Date'].dt.strftime('%Y-%m')
    

    df2 = pd.read_csv("C:\\Users\\pc\\OneDrive\\سطح المكتب\\Unemployment Analysis\\Unemployment_Rate_upto_11_2020.csv").dropna()
    df2.columns = df2.columns.str.strip()
    df2['Date'] = pd.to_datetime(df2['Date'].str.strip(), format='%d-%m-%Y')
    df2['Month'] = df2['Date'].dt.strftime('%Y-%m')
    
    print("✓ [Module: Preprocessing] Data structural integration complete.")
    return df1, df2