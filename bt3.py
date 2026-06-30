from fastapi import FastAPI, Response, status
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]


class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int


@app.post("/registrations")
def create_registration(registration: RegistrationCreate, response: Response):
    student_exists = False
    for s in students:
        if s["id"] == registration.student_id:
            student_exists = True
            break
    if not student_exists:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"detail": "Student not found"}

    target_course = None
    for c in courses:
        if c["id"] == registration.course_id:
            target_course = c
            break
    if not target_course:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"detail": "Course not found"}

    for r in registrations:
        if r["student_id"] == registration.student_id and r["course_id"] == registration.course_id:
            response.status_code = status.HTTP_400_BAD_REQUEST
            return {"detail": "Student already registered this course"}

    current_enrolled = 0
    for r in registrations:
        if r["course_id"] == registration.course_id:
            current_enrolled += 1

    if current_enrolled >= target_course["capacity"]:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"detail": "Course is full"}

    new_registration = {
        "id": len(registrations) + 1,
        "student_id": registration.student_id,
        "course_id": registration.course_id
    }
    registrations.append(new_registration)
    response.status_code = status.HTTP_201_CREATED
    return {
        "message": "Registration created successfully",
        "data": new_registration
    }

#  input API nhạna đối tượng gồm student_id  và course_id trong class
# Thành công sẽ trả về i HTTP 201 Created
# THất bại trả về HTTP 400 Bad Request
