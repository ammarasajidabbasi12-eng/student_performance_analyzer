import pandas as pd
def load_csv(file_name):
    df =pd.read_csv(file_name) 
    df.columns = df.columns.str.strip().str.lower()   
    return df
