import os
import matplotlib.pyplot as plt
from loader import load_csv
from analysis import calculate_average, get_topper
from visualization import *

def main():
    base_dir = os.path.dirname(__file__)   # points to src/
    file_path = os.path.join(base_dir, "..", "data", "students.csv")

    df = load_csv(file_path)

    df = calculate_average(df)

    print("\n📊 Student Data:")
    print(df)

    topper = get_topper(df)
    print("\n🏆 Topper:")
    print(topper["name"], "-", topper["average"])

    student_name= input("enter student name:")
    fig ,axs=plt.subplots(1,3,figsize=(15,5))
    math_plot(df,axs[0])

    student_performance(df,student_name,axs[1])
    plot_scatter(df,axs[2])
    plt.tight_layout()
    plt.show()
if __name__ == "__main__":
    main()