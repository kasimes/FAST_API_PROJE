
from sqlalchemy import Column, Integer, String ,ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    isim = Column(String, index=True)
    soyisim = Column(String, index=True)
    sinif = Column(String, index=True)

    # bir öğrencinin kayıt oldugu dersler 
    enrollments = relationship("Enrollment",back_populates="student")


class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer , primary_key=True ,index=True)
    ders_adi = Column(String ,index=True)
    ogretmen = Column(String , index=True)

    enrollments = relationship("Enrollment",back_populates="course")

    
class Enrollment(Base):
    __tablename__ = "enrollments"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    notu = Column(Integer, nullable=True)

    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")


   