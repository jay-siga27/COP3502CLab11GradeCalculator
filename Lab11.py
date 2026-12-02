import os
import matplotlib.pyplot as plt
def read_students():
    file = open("data/students.txt", "r")
    students = {}

    for line in file:
        line = line.strip()
        student_id = line[:3]
        student_name = line[3:]
        students[student_id] = student_name

    file.close()
    return students

def read_assignments():
    file = open("data/assignments.txt", "r")
    assignments = {}

    for i in range(19):
        name = file.readline().strip()
        assignment_id = file.readline().strip()
        points = int(file.readline().strip())

        assignments[name] = [assignment_id, points]

    file.close()
    return assignments

def read_submissions():
    files = os.listdir("data/submissions")
    submissions = []

    for filename in files:
        file = open("data/submissions/" + filename, "r")
        line = file.readline().strip()
        values = line.split("|")

        student_id = values[0]
        assignment_id = values[1]
        percentage = int(values[2])

        submissions.append([student_id, assignment_id, percentage])

        file.close()
    return submissions

students = read_students()
assignments = read_assignments()
submissions = read_submissions()

def student_grade():
    name = input("What is the student's name: ")
    found = False

    for student_id in students:
        if students[student_id] == name:
            found = True
            student_id_found = student_id
            break

    if found == False:
        print("Student not found")
        return

    total_points = 0

    for submission in submissions:
        if submission[0] == student_id_found:
            for assignment_name in assignments:
                if assignments[assignment_name][0] == submission[1]:
                    points = assignments[assignment_name][1]
                    points_earned = points * (submission[2] / 100)
                    total_points += points_earned

    final_grade = (total_points / 1000) * 100

    return final_grade

def assignment_statistics():
    assignment_name = input("What is the assignment name: ")
    assignment_id = assignments[assignment_name][0]
    percentages =[]
    for submission in submissions:
        if submission[1] == assignment_id:
            percentages.append(submission[2])

    minimum = min(percentages)
    average = round(sum(percentages) / len(percentages))
    maximum = max(percentages)

    print("Minimum: " + str(minimum) + "%")
    print("Maximum: " + str(maximum) + "%")
    print("Average: " + str(average) + "%")


def assignment_histogram():
    assignment_name = input("What is the assignment name: ")
    assignment_id = assignments[assignment_name][0]
    percentages = []

    for submission in submissions:
        if submission[1] == assignment_id:
            percentages.append(submission[2])

    plt.hist(percentages, bins=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
    plt.xlabel("Score (%)")
    plt.ylabel("Number of Students")
    plt.title(assignment_name + " Scores")

    plt.show()

def main():
    print("1. Student Grade")
    print("2. Assignment Statistics")
    print("3. Assignment Histogram")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        grade = student_grade()
        if grade is not None:
            print("Student Grade: " + str(round(grade)) + "%")
    elif choice == 2:
        assignment_statistics()
    elif choice == 3:
        assignment_histogram()
    else:
        print("Invalid choice")

main()
