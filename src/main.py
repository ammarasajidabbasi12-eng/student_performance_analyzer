import os
import matplotlib.pyplot as plt
from loader import *
from analysis import *
from visualization import *

def main():
    base_dir = os.path.dirname(__file__)   # points to src/
    file_path = os.path.join(base_dir, "..", "data", "students.csv")

    df = load_data(file_path)
    print("\n📊 Student Data:")
    print(df)
    df=clean_data(df)
    avg=calculate_average(df)
    top=get_topper(df)
    subject_best, subject_worst = calculate_subject_performance(df)[1:3]
    df,consistent,weak=calculate_student_performance(df)
    relation=calculate_correlation(df)
    plot_top_perfomance(top)
    plot_averagescore(df[['math','science','english']].mean())
    plot_box_plot(df,'math')
    plot_subjectwise_perfomance(df,'math')
    plot_correlation(relation)

if __name__ == "__main__":
    main()