import matplotlib.pyplot as plt

def math_plot(df, ax):
    ax.bar(df['name'], df['math'])
    ax.set_title('Math Score')
    ax.set_xlabel('Name')
    ax.set_ylabel('Score')
    ax.tick_params(axis='x', rotation=45)

def student_performance(df, student_name, ax):
    student = df[
        df['name'].astype(str).str.strip().str.lower() == student_name.strip().lower()
    ]

    if student.empty:
        ax.set_title("Student not found")
        return

    marks = student[['math', 'science', 'english']].iloc[0]
    subjects = ['math', 'science', 'english']

    ax.plot(subjects, marks, marker='o')
    ax.set_title(f'{student_name} Performance')

def plot_scatter(df, ax):
    ax.scatter(df['math'], df['science'])
    ax.set_xlabel('Math Marks')
    ax.set_ylabel('Science Marks')
    ax.set_title('Math vs Science')