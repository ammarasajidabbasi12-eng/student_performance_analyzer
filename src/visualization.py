import matplotlib.pyplot as plt
import seaborn as sns
def plot_averagescore(avg_score):
    plt.bar(avg_score.index,avg_score.values)
    plt.title("average marks")
    plt.xlabel('subjects')
    plt.ylabel('average score')
    plt.savefig("outputs/barchart.png")
    plt.show()
def plot_top_perfomance(topper):
    plt.bar(topper['name'],topper['average'])
    plt.title('top performer')
    plt.xlabel('student')
    plt.ylabel('total marks')
    plt.xticks(rotation=45)
    plt.savefig("outputs/barchart.png")
    plt.show()
def plot_subjectwise_perfomance(df,subject):
    plt.hist(df[subject],bins=5)
    plt.title(f'{subject.capitalize()} distribution')
    plt.xlabel('subject')
    plt.ylabel('frequency')
    plt.savefig("outputs/histogram.png")
    plt.show()
def plot_box_plot(df,subject):
    plt.boxplot(df[subject])
    plt.title(f'{subject.capitalize()} BOXPLOT')
    plt.savefig("outputs/boxplot.png")

    plt.show()
def plot_correlation(corr):
    sns.heatmap(corr,annot=True,cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.savefig("outputs/heatmap.png")
    plt.show()
