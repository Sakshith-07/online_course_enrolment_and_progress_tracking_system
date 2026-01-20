from db import get_connection

def insert_sample_data():
    """Inserts sample data into the database."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Students
    cursor.executemany('INSERT OR IGNORE INTO Students (name, email, registration_date) VALUES (?, ?, ?)', [
        ('Alice Johnson', 'alice@example.com', '2023-01-15'),
        ('Bob Smith', 'bob@example.com', '2023-02-20'),
        ('Charlie Brown', 'charlie@example.com', '2023-03-10')
    ])
    # Courses
    cursor.executemany('INSERT OR IGNORE INTO Courses (title, description, instructor, created_date) VALUES (?, ?, ?, ?)', [
        ('Introduction to SQL', 'Learn basics of SQL queries', 'Dr. Data', '2023-01-01'),
        ('Advanced DBMS', 'Deep dive into database management', 'Prof. Schema', '2023-01-05')
    ])
    # Enrollments
    cursor.executemany('INSERT OR IGNORE INTO Enrollments (student_id, course_id, enrollment_date, status) VALUES (?, ?, ?, ?)', [
        (1, 1, '2023-01-20', 'completed'),
        (2, 1, '2023-02-25', 'in_progress'),
        (3, 2, '2023-03-15', 'enrolled')
    ])
    # Modules
    cursor.executemany('INSERT OR IGNORE INTO Modules (course_id, title, order_in_course) VALUES (?, ?, ?)', [
        (1, 'Basics', 1),
        (1, 'Queries', 2),
        (2, 'Normalization', 1)
    ])
    # Lessons
    cursor.executemany('INSERT OR IGNORE INTO Lessons (module_id, title, content, duration_minutes) VALUES (?, ?, ?, ?)', [
        (1, 'What is SQL?', 'Intro content...', 30),
        (2, 'SELECT Statements', 'Query examples...', 45),
        (3, '3NF Explained', 'Normalization rules...', 60)
    ])
    # Progress
    cursor.executemany('INSERT OR IGNORE INTO Progress (student_id, lesson_id, start_date, completion_date, status) VALUES (?, ?, ?, ?, ?)', [
        (1, 1, '2023-01-21', '2023-01-22', 'completed'),
        (2, 1, '2023-02-26', None, 'in_progress')
    ])
    # Assessments
    cursor.executemany('INSERT OR IGNORE INTO Assessments (lesson_id, title, type, max_score) VALUES (?, ?, ?, ?)', [
        (1, 'SQL Basics Quiz', 'quiz', 100.0),
        (2, 'Query Assignment', 'assignment', 50.0)
    ])
    # Grades
    cursor.executemany('INSERT OR IGNORE INTO Grades (student_id, assessment_id, score, submission_date) VALUES (?, ?, ?, ?)', [
        (1, 1, 95.0, '2023-01-23'),
        (2, 1, 80.0, '2023-02-28')
    ])
    
    conn.commit()
    conn.close()
    print("Sample data inserted successfully!")