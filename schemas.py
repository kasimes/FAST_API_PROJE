from pydantic import BaseModel

# Student
class StudentBase(BaseModel):
    isim: str
    soyisim: str
    sinif: str   # modelde varsa ekle

class StudentCreate(StudentBase):
    pass

class StudentUpdate(StudentBase):
    pass

class StudentOut(StudentBase):
    id: int
    class Config:
        orm_mode = True

# Course
class CourseBase(BaseModel):
    ders_adi: str
    ogretmen: str

class CourseCreate(CourseBase):
    pass

class CourseOut(CourseBase):
    id: int
    class Config:
        orm_mode = True

# Enrollment
class EnrollmentBase(BaseModel):
    student_id: int
    course_id: int
    notu: int | None = None

class EnrollmentCreate(EnrollmentBase):
    pass

class EnrollmentOut(EnrollmentBase):
    id: int
    class Config:
        orm_mode = True
