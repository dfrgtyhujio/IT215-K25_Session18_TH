from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from service import *
from schema import *

router = APIRouter(
    prefix="",
    tags=["Students"]
)


@router.get("/students/{student_id}",response_model = StudentDetailResponse)
def get_student_detail(student_id: int,db: Session = Depends(get_db)):
    student = handle_get_student_detail(student_id,db)

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sinh viên không tồn tại"
        )

    return student


@router.post("/enrollments",response_model=EnrollmentResponse,status_code=status.HTTP_201_CREATED)
def create_enrollment(payload: EnrollmentCreate,db: Session = Depends(get_db)):
    enrollment = handle_create_enrollment(payload,db)

    if enrollment == "NOT_FOUND_STUDENT":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sinh viên không tồn tại"
        )

    if enrollment == "INACTIVE_STUDENT":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sinh viên không hoạt động"
        )

    if enrollment == "NOT_FOUND_COURSE":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Khóa học không tồn tại"
        )

    if enrollment == "CLOSED_COURSE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Khóa học đã đóng"
        )

    if enrollment == "EXISTS":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sinh viên đã đăng ký khóa học"
        )

    return enrollment