import matplotlib.pyplot as plt
from data import students, names, subjects
from analysis import calculate_average
def student_performance_graph():

    average_marks = calculate_average()

    plt.figure(figsize=(8, 5))
    plt.bar(names, average_marks)

    plt.title("Student Performance Analysis")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")

    plt.show()
def subject_performance_graph():

    subject_average = students.mean(axis=0)

    plt.figure(figsize=(8, 5))
    plt.bar(subjects, subject_average)

    plt.title("Subject-wise Performance")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")

    plt.show()