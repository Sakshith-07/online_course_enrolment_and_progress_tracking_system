import sqlite3
from db import get_connection

def add_student():
    """Prompts user to add a new student."""
    name = input("Enter student name: ").strip()
    email = input("Enter student email: ").strip()
    reg_date = input("Enter registration date (YYYY-MM-DD): ").strip()
    
    if not name or not email or not reg_date:
        print("All fields are required.")
        return
    
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('INSERT INTO Students (name, email, registration_date) VALUES (?, ?, ?)', (name, email, reg_date))
        conn.commit()
        print(f"Student '{name}' added successfully!")
    except sqlite3.IntegrityError:
        print("Error: Email already exists.")
    finally:
        conn.close()

def add_course():
    """Prompts user to add a new course."""
    title = input("Enter course title: ").strip()
    description = input("Enter course description: ").strip()
    instructor = input("Enter instructor name: ").strip()
    created_date = input("Enter created date (YYYY-MM-DD): ").strip()
    
    if not title or not instructor or not created_date:
        print("Title, instructor, and created date are required.")
        return
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO Courses (title, description, instructor, created_date) VALUES (?, ?, ?, ?)', (title, description, instructor, created_date))
    conn.commit()
    conn.close()
    print(f"Course '{title}' added successfully!")

def enroll_student():
    """Prompts user to enroll a student in a course."""
    student_id = int(input("Enter student ID: ").strip())
    course_id = int(input("Enter course ID: ").strip())
    enrollment_date = input("Enter enrollment date (YYYY-MM-DD): ").strip()
    status = input("Enter status (enrolled/in_progress/completed/dropped): ").strip()
    
    if status not in ['enrolled', 'in_progress', 'completed', 'dropped']:
        print("Invalid status.")
        return
    
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('INSERT INTO Enrollments (student_id, course_id, enrollment_date, status) VALUES (?, ?, ?, ?)', (student_id, course_id, enrollment_date, status))
        conn.commit()
        print("Enrollment added successfully!")
    except sqlite3.IntegrityError:
        print("Error: Student already enrolled in this course.")
    finally:
        conn.close()

def add_module():
    """Prompts user to add a module to a course."""
    course_id = int(input("Enter course ID: ").strip())
    title = input("Enter module title: ").strip()
    order = int(input("Enter order in course: ").strip())
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO Modules (course_id, title, order_in_course) VALUES (?, ?, ?)', (course_id, title, order))
    conn.commit()
    conn.close()
    print(f"Module '{title}' added successfully!")

def add_lesson():
    """Prompts user to add a lesson to a module."""
    module_id = int(input("Enter module ID: ").strip())
    title = input("Enter lesson title: ").strip()
    content = input("Enter lesson content: ").strip()
    duration = int(input("Enter duration in minutes: ").strip())
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO Lessons (module_id, title, content, duration_minutes) VALUES (?, ?, ?, ?)', (module_id, title, content, duration))
    conn.commit()
    conn.close()
    print(f"Lesson '{title}' added successfully!")

def update_progress():
    """Prompts user to update student progress on a lesson."""
    student_id = int(input("Enter student ID: ").strip())
    lesson_id = int(input("Enter lesson ID: ").strip())
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    completion_date = input("Enter completion date (YYYY-MM-DD or leave blank): ").strip() or None
    status = input("Enter status (not_started/in_progress/completed): ").strip()
    
    if status not in ['not_started', 'in_progress', 'completed']:
        print("Invalid status.")
        return
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT OR REPLACE INTO Progress (student_id, lesson_id, start_date, completion_date, status) VALUES (?, ?, ?, ?, ?)', (student_id, lesson_id, start_date, completion_date, status))
    conn.commit()
    conn.close()
    print("Progress updated successfully!")

def add_assessment():
    """Prompts user to add an assessment to a lesson."""
    lesson_id = int(input("Enter lesson ID: ").strip())
    title = input("Enter assessment title: ").strip()
    type_ = input("Enter type (quiz/assignment/exam): ").strip()
    max_score = float(input("Enter max score: ").strip())
    
    if type_ not in ['quiz', 'assignment', 'exam']:
        print("Invalid type.")
        return
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO Assessments (lesson_id, title, type, max_score) VALUES (?, ?, ?, ?)', (lesson_id, title, type_, max_score))
    conn.commit()
    conn.close()
    print(f"Assessment '{title}' added successfully!")

def add_grade():
    """Prompts user to add a grade for a student on an assessment."""
    student_id = int(input("Enter student ID: ").strip())
    assessment_id = int(input("Enter assessment ID: ").strip())
    score = float(input("Enter score: ").strip())
    submission_date = input("Enter submission date (YYYY-MM-DD): ").strip()
    
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('INSERT INTO Grades (student_id, assessment_id, score, submission_date) VALUES (?, ?, ?, ?)', (student_id, assessment_id, score, submission_date))
        conn.commit()
        print("Grade added successfully!")
    except sqlite3.IntegrityError:
        print("Error: Grade already exists for this student and assessment.")
    finally:
        conn.close()