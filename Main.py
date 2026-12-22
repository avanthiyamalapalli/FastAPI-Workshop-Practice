from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

details = []
student_id = 1


# Student Model
class Student(BaseModel):
    name: str
    age: int
    branch: str
    marks: float


# POST - Add Student
@app.post("/student")
def create_std(student: Student):
    global student_id

    new_student = {
        "id": student_id,
        "name": student.name,
        "age": student.age,
        "branch": student.branch,
        "marks": student.marks
    }

    details.append(new_student)
    student_id += 1

    return {
        "message": "Successfully student added",
        "student": new_student
    }


# GET - Retrieve All Students
@app.get("/student")
def get_details():

    if len(details) == 0:
        return {
            "message": "Students are not added"
        }

    return {
        "message": "Students retrieved successfully",
        "students": details
    }


# GET - Retrieve Student By ID
@app.get("/student/{student_id}")
def details_by_id(student_id: int):

    for s in details:
        if s["id"] == student_id:
            return {
                "message": "Student found",
                "student_details": s
            }

    return {
        "message": "Student not found"
    }


# PUT - Update Student
@app.put("/student/{student_id}")
def updating(student_id: int, updated_student: Student):

    for s in details:
        if s["id"] == student_id:

            s["name"] = updated_student.name
            s["age"] = updated_student.age
            s["branch"] = updated_student.branch
            s["marks"] = updated_student.marks

            return {
                "message": "Student details updated",
                "student": s
            }

    return {
        "message": "Student not found with that ID"
    }


# DELETE - Delete Student
@app.delete("/student/{student_id}")
def deleting(student_id: int):

    for s in details:
        if s["id"] == student_id:

            details.remove(s)

            return {
                "message": "Deleted successfully",
                "deleted_student": s
            }

    return {
        "message": "Student with that ID not available"
    }
