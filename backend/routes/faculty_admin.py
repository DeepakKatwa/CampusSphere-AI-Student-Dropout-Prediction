from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Faculty, Student, FacultyStudent

router = APIRouter(prefix="/faculty-admin", tags=["Faculty Assignment"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/faculty")
def get_faculty(db: Session = Depends(get_db)):
    faculty = db.query(Faculty).order_by(Faculty.id).all()
    return [
        {"id": f.id, "name": f.faculty_name, "email": f.email, "department": f.department}
        for f in faculty
    ]


@router.get("/students")
def get_students(db: Session = Depends(get_db)):
    students = db.query(Student).order_by(Student.id).all()
    result = []
    for student in students:
        # Kept for compatibility with other pages that may still use faculty data.
        assignment = db.query(FacultyStudent).filter(
            FacultyStudent.student_id == student.id
        ).first()
        faculty_name = None
        faculty_id = None
        if assignment:
            faculty = db.query(Faculty).filter(Faculty.id == assignment.faculty_id).first()
            if faculty:
                faculty_id = faculty.id
                faculty_name = faculty.faculty_name

        result.append({
            "id": student.id,
            "usn": student.usn,
            "name": student.name,
            "email": student.email,
            "branch": student.branch,
            "semester": student.semester,
            "cgpa": float(student.cgpa) if student.cgpa is not None else None,
            "attendance": float(student.attendance) if student.attendance is not None else None,
            "section": student.section,
            "faculty_id": faculty_id,
            "faculty_name": faculty_name,
        })
    return result


@router.post("/assign-section")
def assign_student_section(
    student_id: int,
    section: str,
    db: Session = Depends(get_db),
):
    normalized_section = section.strip().upper()
    if normalized_section not in {"A", "B", "C"}:
        raise HTTPException(status_code=400, detail="Section must be A, B, or C")

    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.section = normalized_section
    db.commit()
    db.refresh(student)
    return {
        "message": f"Student assigned to Section {normalized_section} successfully.",
        "student_id": student.id,
        "section": student.section,
    }


# Legacy faculty-assignment endpoints are retained for compatibility with other pages.
@router.post("/assign")
def assign_student(faculty_id: int, student_id: int, db: Session = Depends(get_db)):
    faculty = db.query(Faculty).filter(Faculty.id == faculty_id).first()
    if not faculty:
        raise HTTPException(status_code=404, detail="Faculty not found")
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    assignment = db.query(FacultyStudent).filter(
        FacultyStudent.student_id == student_id
    ).first()
    if assignment:
        assignment.faculty_id = faculty_id
    else:
        assignment = FacultyStudent(faculty_id=faculty_id, student_id=student_id)
        db.add(assignment)
    db.commit()
    return {"message": "Faculty assigned successfully"}


@router.delete("/assignment/{student_id}")
def remove_assignment(student_id: int, db: Session = Depends(get_db)):
    assignment = db.query(FacultyStudent).filter(
        FacultyStudent.student_id == student_id
    ).first()
    if not assignment:
        raise HTTPException(status_code=404, detail="Faculty assignment not found")
    db.delete(assignment)
    db.commit()
    return {"message": "Faculty assignment removed successfully"}
