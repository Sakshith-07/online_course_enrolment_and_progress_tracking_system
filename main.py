from db import create_tables, reset_db
from data import insert_sample_data
from reports import generate_all_reports
from user_interface import (
    add_student, add_course, enroll_student, add_module, add_lesson,
    update_progress, add_assessment, add_grade
)

def main():
    # Optional: Reset DB for fresh start
    reset_db()
    
    # Create tables
    create_tables()
    
    # Insert sample data (optional, or skip for user-only input)
    insert_sample_data()
    
    # Interactive menu
    while True:
        print("\n=== Online Learning Platform Menu ===")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Enroll Student in Course")
        print("4. Add Module to Course")
        print("5. Add Lesson to Module")
        print("6. Update Student Progress")
        print("7. Add Assessment to Lesson")
        print("8. Add Grade for Assessment")
        print("9. Generate All Reports")
        print("10. Exit")
        
        choice = input("Choose an option (1-10): ").strip()
        
        if choice == '1':
            add_student()
        elif choice == '2':
            add_course()
        elif choice == '3':
            enroll_student()
        elif choice == '4':
            add_module()
        elif choice == '5':
            add_lesson()
        elif choice == '6':
            update_progress()
        elif choice == '7':
            add_assessment()
        elif choice == '8':
            add_grade()
        elif choice == '9':
            generate_all_reports()
        elif choice == '10':
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number between 1 and 10.")

if __name__ == "__main__":
    main()