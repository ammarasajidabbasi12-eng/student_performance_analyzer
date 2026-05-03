import pandas as pd
print("🔥 ANALYSIS FILE IS RUNNING 🔥")
#adding new column average
def calculate_average(df):
    df['average'] = df[['math', 'science', 'english']].mean(axis=1)
    return df
#top performer
def get_topper(df):
    return df.loc[df['average'].idxmax()]
    
#top three students
def get_top_three(df):
    return df.sort_values(by='average',ascending=False).head(3)
#subjectwise performnace
def calculate_subject_performance(df):
    subject_avg=df[['math','science','english']].mean(axis=0)
    return df,subject_avg.idxmax(),subject_avg.idxmin()
def calculate_student_performance(df):
    df['score_std']=df[['math','science','english']].std(axis=1)
    return df,df.loc[df['score_std'].idxmin()],df.loc[df['score_std'].idxmax()]
def calculate_correlation(df):
 correlation= df.corr(numeric_only=True)
 return correlation