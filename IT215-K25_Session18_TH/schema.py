from pydantic import BaseModel, ConfigDict

class DepartmentCreate(BaseModel):
    name: str


class DepartmentResponse(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)



class StudentCreate(BaseModel):
    full_name: str
    status: str
    department_id: int


class StudentResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department_id: int

    model_config = ConfigDict(from_attributes=True)

class CourseCreate(BaseModel):
    name: str
    status: str


class CourseResponse(BaseModel):
    id: int
    name: str
    status: str

    model_config = ConfigDict(from_attributes=True)



class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int

    model_config = ConfigDict(from_attributes=True)


class StudentDetailResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentResponse
    courses: list[CourseResponse]

    model_config = ConfigDict(from_attributes=True)