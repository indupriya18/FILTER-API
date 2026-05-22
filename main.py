from fastapi import FastAPI

app = FastAPI()

students = []

# HOME API
@app.get("/")
def home():
    return {"message": "FastAPI Working"}

# CREATE STUDENT
@app.post("/students")
def create_student(name: str, age: int):

    student = {
        "name": name,
        "age": age
    }

    students.append(student)

    return {
        "message": "Student Added",
        "data": student
    }

# GET + FILTER STUDENTS
@app.get("/students")
def get_students(name: str = None, age: int = None): # type: ignore

    result = []

    for student in students:

        # Name filter
        if name and student["name"] != name:
            continue

        # Age filter
        if age and student["age"] != age:
            continue

        result.append(student)

    return {
        "students": result
    }

# UPDATE STUDENT
@app.put("/students/{student_id}")
def update_student(student_id: int, name: str, age: int):

    if student_id >= len(students):
        return {"message": "Student Not Found"}

    students[student_id] = {
        "name": name,
        "age": age
    }

    return {
        "message": "Student Updated",
        "data": students[student_id]
    }

# DELETE STUDENT
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id >= len(students):
        return {"message": "Student Not Found"}

    deleted_student = students.pop(student_id)

    return {
        "message": "Student Deleted",
        "data": deleted_student
    }