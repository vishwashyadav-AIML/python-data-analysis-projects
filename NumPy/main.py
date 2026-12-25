from data import students, subjects, names
from analysis import (
    calculate_total,
    calculate_average,
    find_topper,
    generate_ranking,
    classify_students,
    subject_analysis
)
from visualization import (
    student_performance_graph,
    subject_performance_graph
)

while True:
    print("\n===== STUDENT PERFORMANCE ANALYTICS =====")
    print("1. Show All Students")
    print("2. Show Total Marks")
    print("3. Show Average Marks")
    print("4. Show Topper")
    print("5. Show Student Ranking")
    print("6. Performance Classification")
    print("7. Subject Analysis")
    print("8. Student Performance Graph")
    print("9. Subject Performance Graph")
    print("10. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        print("\nStudent Data:")
        for i in range(len(names)):
            print(names[i], students[i])

    elif choice == "2":
        print("\nTotal Marks:", calculate_total())

    elif choice == "3":
        print("\nAverage Marks:", calculate_average())

    elif choice == "4":
        name, marks = find_topper()
        print("\nTopper:", name)
        print("Total Marks:", marks)

    elif choice == "5":
        print("\nStudent Ranking:")
        for rank, (name, marks) in enumerate(generate_ranking(), 1):
            print(rank, name, marks)

    elif choice == "6":
        print("\nPerformance Classification:")
        for name, category in classify_students():
            print(name, ":", category)

    elif choice == "7":
        averages, best, lowest = subject_analysis()

        for i in range(len(subjects)):
            print(subjects[i], ":", averages[i])

        print("Best Subject:", best)
        print("Lowest Performing Subject:", lowest)

    elif choice == "8":
        student_performance_graph()

    elif choice == "9":
        subject_performance_graph()

    elif choice == "10":
        print("Thank you for using Student Analytics System!")
        break

    else:
        print("Invalid Choice! Try Again.")