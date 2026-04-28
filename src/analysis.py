import pandas as pd
print("🔥 ANALYSIS FILE IS RUNNING 🔥")
def calculate_average(df):
    df['average'] = df[['math', 'science', 'english']].mean(axis=1)
    return df

def get_topper(df):
    top_student = df.loc[df['average'].idxmax()]
    return top_student