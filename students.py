
import json
import os

FILE_NAME = "students.json"


def get_all_students():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def add_student(student):
    students = get_all_students()

    student_id = student.get("Student ID", "").strip()

    if not student_id:
        raise ValueError("Student ID is required.")

    for existing_student in students:
        if existing_student.get("Student ID") == student_id:
            raise ValueError("This Student ID already exists.")

    students.append(student)

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)
