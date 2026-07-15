from sqlalchemy.orm import Session
from models import *
from schema import *

def handle_get_student_detail(student_id: int, db: Session):
    student = (db.query(StudentModel).filter(StudentModel.id == student_id).first())

    if not student:
        return None

    department = (db.query(DepartmentModel).filter(DepartmentModel.id == student.department_id).first())

    enrollments = (db.query(EnrollmentModel).filter(EnrollmentModel.student_id == student_id).all())

    courses = []

    for enrollment in enrollments:
        course = (db.query(CourseModel).filter(CourseModel.id == enrollment.course_id).first())

        if course:
            courses.append(course)

    return {
        "id": student.id,
        "full_name": student.full_name,
        "status": student.status,
        "department": department,
        "courses": courses
    }


def handle_create_enrollment(payload: EnrollmentCreate,db: Session):
    find_student = (db.query(StudentModel).filter(StudentModel.id == payload.student_id).first())

    if not find_student:
        return "NOT_FOUND_STUDENT"

    if find_student.status != "ACTIVE":
        return "INACTIVE_STUDENT"

    find_course = (db.query(CourseModel).filter(CourseModel.id == payload.course_id).first())

    if not find_course:
        return "NOT_FOUND_COURSE"

    if find_course.status != "OPEN":
        return "CLOSED_COURSE"

    check_enrollment = (
        db.query(EnrollmentModel)
        .filter(
            EnrollmentModel.student_id == payload.student_id,
            EnrollmentModel.course_id == payload.course_id
        )
        .first()
    )

    if check_enrollment:
        return "EXISTS"

    new_enrollment = EnrollmentModel(student_id=payload.student_id,course_id=payload.course_id)

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment