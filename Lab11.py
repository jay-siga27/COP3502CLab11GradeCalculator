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
