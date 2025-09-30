from fastapi import FastAPI, Request, Form, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import Base, engine, SessionLocal
from models import Student, Course, Enrollment
from routers import students, courses, enrollments

# DB tablolarını oluştur
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Okul Yönetim Sistemi")

# Templates ve static dosyaları mount et
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Router'ları ekle
app.include_router(students.router, prefix="/students", tags=["Students"])
app.include_router(courses.router, prefix="/courses", tags=["Courses"])
app.include_router(enrollments.router, prefix="/enrollments", tags=["Enrollments"])

# DB session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 🔹 Ana sayfa - Öğrenci listesi ve ekleme formu
@app.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    students = db.query(Student).all()
    return templates.TemplateResponse("students.html", {"request": request, "students": students})

# 🔹 Form ile öğrenci ekleme
@app.post("/add_student")
def add_student(request: Request, 
                isim: str = Form(...), 
                soyisim: str = Form(...), 
                sinif: str = Form(...), 
                db: Session = Depends(get_db)):
    new_student = Student(isim=isim, soyisim=soyisim, sinif=sinif)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    students = db.query(Student).all()
    return templates.TemplateResponse("students.html", {"request": request, "students": students})

# 🔹 Dersler sayfası (GET)
@app.get("/courses_page")
def courses_page(request: Request, db: Session = Depends(get_db)):
    courses = db.query(Course).all()
    return templates.TemplateResponse("courses.html", {"request": request, "courses": courses})

# 🔹 Ders ekleme formu (POST)
@app.post("/add_course")
def add_course(request: Request, 
               ders_adi: str = Form(...), 
               ogretmen: str = Form(...), 
               db: Session = Depends(get_db)):
    new_course = Course(ders_adi=ders_adi, ogretmen=ogretmen)
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    courses = db.query(Course).all()
    return templates.TemplateResponse("courses.html", {"request": request, "courses": courses})

# 🔹 Kayıt sayfası (GET)
@app.get("/enrollments_page")
def enrollments_page(request: Request, db: Session = Depends(get_db)):
    enrollments = db.query(Enrollment).all()
    students = db.query(Student).all()
    courses = db.query(Course).all()
    return templates.TemplateResponse(
        "enrollments.html", 
        {"request": request, "enrollments": enrollments, "students": students, "courses": courses}
    )

# 🔹 Kayıt ekleme formu (POST)
@app.post("/add_enrollment")
def add_enrollment(request: Request, 
                   student_id: int = Form(...), 
                   course_id: int = Form(...), 
                   notu: int = Form(None), 
                   db: Session = Depends(get_db)):
    new_enrollment = Enrollment(student_id=student_id, course_id=course_id, notu=notu)
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    enrollments = db.query(Enrollment).all()
    students = db.query(Student).all()
    courses = db.query(Course).all()
    return templates.TemplateResponse(
        "enrollments.html", 
        {"request": request, "enrollments": enrollments, "students": students, "courses": courses}
    )
