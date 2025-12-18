# app.py
# ትክክለኛ imports (relative imports ከ Python script በቀላሉ ይሰራሉ)
from students.studentsservice import student_menu
from courses.coursesservice import course_menu
from results.resultsservice import results_menu
from gradesreport.gradesreport import grade_report_menu

def main_menu():
    while True:
        print("\n===== GPA CALCULATOR =====")
        print("1. Students")
        print("2. Courses")
        print("3. Results")
        print("4. Grade Reports")
        print("5. Exit")

        try:
            choice = int(input("Select an option: "))
        except ValueError:
            print("Invalid input. Please enter a number from 1 to 5.")
            continue

        if choice == 1:
            student_menu()
        elif choice == 2:
            course_menu()
        elif choice == 3:
            results_menu()
        elif choice == 4:
            grade_report_menu()
        elif choice == 5:
            print("Exiting program...")
            break
        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main_menu()
