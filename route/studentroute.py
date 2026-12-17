
from fastapi import APIRouter, HTTPException, Response, status
from typing import Optional

from model.studentmodel import Student
from controller.studentcontroller import (
    create_student,
    get_all_students,
    get_student_by_id,
    update_student,
    delete_student
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# 1. POST - Create Student
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_student_api(student: Student):
    result = create_student(student)

    if result is None:
        raise HTTPException(
            status_code=400,
            detail="Student ID already exists"
        )

    return result


# 2. GET - Get All Students
@router.get("/")
def get_all_students_api(course: Optional[str] = None):
    return get_all_students(course)


# 3. GET - Get Student By ID
@router.get("/{student_id}")
def get_student_api(student_id: int):
    student = get_student_by_id(student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# 4. PUT - Update Student
@router.put("/{student_id}")
def update_student_api(student_id: int, student: Student):
    updated = update_student(student_id, student)

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found or ID mismatch"
        )

    return updated


# 5. DELETE - Delete Student
@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student_api(student_id: int):
    deleted = delete_student(student_id)

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
