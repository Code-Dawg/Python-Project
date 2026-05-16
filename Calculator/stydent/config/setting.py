import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directory
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# Database file
STUDENTS_FILE = DATA_DIR / "students.json"

# Application settings
APP_NAME = "Student Management System"
APP_VERSION = "1.0.0"