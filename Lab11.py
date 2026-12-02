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