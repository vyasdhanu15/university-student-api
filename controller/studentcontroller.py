
from model.studentmodel import Student

# In-memory storage
students = []


# 1. Create Student
def create_student(student: Student):
    for s in students:
        if s.id == student.id:
            return None

    students.append(student)
    return student


# 2. Get All Students
def get_all_students(course=None):
    if course:
        return [
            s for s in students
            if s.course.lower() == course.lower()
        ]

    return students


# 3. Get Student By ID
def get_student_by_id(student_id: int):
    for student in students:
        if student.id == student_id:
            return student

    return None


# 4. Update Student
def update_student(student_id: int, student: Student):
    for index, old_student in enumerate(students):
        if old_student.id == student_id:

            if student.id != student_id:
                return None

            students[index] = student
            return student

    return None


# 5. Delete Student
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student.id == student_id:
            return students.pop(index)

    return None
