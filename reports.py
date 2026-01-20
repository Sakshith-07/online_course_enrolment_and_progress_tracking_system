from db import get_connection

def enrollment_summary_report():
    """Generates and prints the enrollment summary report."""
    conn = get_connection()
    cursor = conn.cursor()
    
    print("=== Enrollment Summary Report ===")
    cursor.execute('''
        SELECT c.title AS course_title, COUNT(e.enrollment_id) AS total_enrollments
        FROM Courses c
        LEFT JOIN Enrollments e ON c.course_id = e.course_id
        GROUP BY c.course_id
    ''')
    for row in cursor.fetchall():
        print(f"Course: {row[0]}, Enrollments: {row[1]}")
    
    conn.close()

def student_progress_report():
    """Generates and prints the student progress report."""
    conn = get_connection()
    cursor = conn.cursor()
    
    print("\n=== Student Progress Report ===")
    cursor.execute('''
        SELECT s.name AS student_name, c.title AS course_title,
               COUNT(p.progress_id) AS lessons_completed,
               (SELECT COUNT(l.lesson_id) FROM Lessons l
                JOIN Modules m ON l.module_id = m.module_id
                WHERE m.course_id = c.course_id) AS total_lessons,
               ROUND((COUNT(p.progress_id) * 1.0 / (SELECT COUNT(l.lesson_id) FROM Lessons l
                                                    JOIN Modules m ON l.module_id = m.module_id
                                                    WHERE m.course_id = c.course_id)) * 100, 2) AS completion_percentage
        FROM Students s
        JOIN Enrollments e ON s.student_id = e.student_id
        JOIN Courses c ON e.course_id = c.course_id
        LEFT JOIN Progress p ON s.student_id = p.student_id
            AND p.lesson_id IN (SELECT l.lesson_id FROM Lessons l
                                JOIN Modules m ON l.module_id = m.module_id
                                WHERE m.course_id = c.course_id)
            AND p.status = 'completed'
        GROUP BY s.student_id, c.course_id
    ''')
    for row in cursor.fetchall():
        print(f"Student: {row[0]}, Course: {row[1]}, Completed: {row[2]}/{row[3]}, Percentage: {row[4]}%")
    
    conn.close()

def assessment_performance_report():
    """Generates and prints the assessment performance report."""
    conn = get_connection()
    cursor = conn.cursor()
    
    print("\n=== Assessment Performance Report ===")
    cursor.execute('''
        SELECT c.title AS course_title, AVG(g.score) AS average_score, COUNT(g.grade_id) AS total_grades
        FROM Courses c
        JOIN Modules m ON c.course_id = m.course_id
        JOIN Lessons l ON m.module_id = l.module_id
        JOIN Assessments a ON l.lesson_id = a.lesson_id
        JOIN Grades g ON a.assessment_id = g.assessment_id
        GROUP BY c.course_id
    ''')
    for row in cursor.fetchall():
        print(f"Course: {row[0]}, Avg Score: {row[1]:.2f}, Total Grades: {row[2]}")
    
    conn.close()

def top_performers_report():
    """Generates and prints the top performers report."""
    conn = get_connection()
    cursor = conn.cursor()
    
    print("\n=== Top Performers Report ===")
    cursor.execute('''
        SELECT s.name AS student_name, AVG(g.score) AS average_score
        FROM Students s
        JOIN Grades g ON s.student_id = g.student_id
        GROUP BY s.student_id
        ORDER BY average_score DESC
        LIMIT 10
    ''')
    for row in cursor.fetchall():
        print(f"Student: {row[0]}, Avg Score: {row[1]:.2f}")
    
    conn.close()

def generate_all_reports():
    """Runs all report functions."""
    enrollment_summary_report()
    student_progress_report()
    assessment_performance_report()
    top_performers_report()