import json
from typing import List, Optional
from models.student import Student
from config.settings import STUDENTS_FILE


class StudentService:
    """Service class for student CRUD operations"""
    
    def __init__(self):
        self.students: List[Student] = []
        self.load_students()
    
    def load_students(self) -> None:
        """Load students from file"""
        if STUDENTS_FILE.exists():
            try:
                with open(STUDENTS_FILE, 'r') as f:
                    data = json.load(f)
                    self.students = [Student.from_dict(s) for s in data]
            except json.JSONDecodeError:
                self.students = []
        else:
            self.students = []
    