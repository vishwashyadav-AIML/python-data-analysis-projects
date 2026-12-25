import numpy as np
from data import students, subjects, names
# 1. Calculate Total Marks
def calculate_total():
    return np.sum(students, axis=1)
# 2. Calculate Average Marks
def calculate_average():
    return np.mean(students, axis=1)
# 3. Find Topper
def find_topper():
    total_marks = calculate_total()
    topper_index = np.argmax(total_marks)

    return names[topper_index], total_marks[topper_index]
# 4. Generate Ranking
def generate_ranking():
    total_marks = calculate_total()
    ranking = np.argsort(total_marks)[::-1]
    result = []
    for index in ranking:
        result.append((names[index], total_marks[index]))
    return result
# 5. Classify Students
def classify_students():
    average_marks = calculate_average()
    result = []

    for i in range(len(names)):

        avg = average_marks[i]

        if avg >= 90:
            category = "Excellent"

        elif avg >= 80:
            category = "Very Good"

        elif avg >= 70:
            category = "Good"

        else:
            category = "Needs Improvement"

        result.append((names[i], category))

    return result
# 6. Subject Analysis
def subject_analysis():
    subject_avg = np.mean(students, axis=0)

    best_index = np.argmax(subject_avg)
    lowest_index = np.argmin(subject_avg)

    return subject_avg, subjects[best_index], subjects[lowest_index]