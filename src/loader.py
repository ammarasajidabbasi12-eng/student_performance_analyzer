import pandas as pd
def load_data(file_path):
    """Load dataset"""
    df = pd.read_csv(file_path)
    print("✅ Data loaded successfully")
    return df
def clean_data(df):
    #handle missing strings
    df=df.fillna({c:'unknown' for c in df.select_dtypes(include='object').columns})
    #handle missing values
    df=df.fillna(df.mean(numeric_only=True))
    return df