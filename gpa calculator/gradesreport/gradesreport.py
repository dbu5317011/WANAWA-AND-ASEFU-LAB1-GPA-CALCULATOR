# gpa_calculator.py
from results.resultsservice import get_results
from courses.coursesservice import get_course

# Dictionary mapping letter grades to point values
grade_points = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2,
    "E": 1,
    "F": 0
}

def calculate_gpa(student_id):
    """
    Calculates the Total Credits, Total Grade Points, and GPA for a student.
    """
    results = get_results(student_id)
    if not results:
        return 0, 0, 0.0

    total_credit = 0
    total_grade_points = 0

    for course_code, grade in results.items():
        course = get_course(course_code)
        if course:
            credit = course["credit"]
            # Convert grade to uppercase to match dictionary keys
            gp = grade_points.get(grade.upper(), 0)

            total_credit += credit
            total_grade_points += gp * credit

    # Avoid division by zero if no credits are found
    gpa = total_grade_points / total_credit if total_credit > 0 else 0
    return total_credit, total_grade_points, gpa

def grade_report_menu():
    """
    Interactive menu to display the grade report for a student.
    """
    print("\n" + "="*30)
    print("   STUDENT GRADE REPORT")
    print("="*30)
    
    student_id = input("Enter Student ID (e.g., S001): ").strip().upper()
    
    total_credit, total_gp, gpa = calculate_gpa(student_id)
    
    if total_credit == 0:
        print(f"\nNo records found for Student ID: {student_id}")
    else:
        print("\n--- REPORT SUMMARY ---")
        print(f"Student ID:     {student_id}")
        print(f"Total Credits:  {total_credit}")
        print(f"Total Points:   {total_gp}")
        print(f"Final GPA:      {gpa:.2f}")
    print("="*30)

# This block runs the menu when you execute the file
if __name__ == "__main__":
    while True:
        grade_report_menu()
        cont = input("\nCheck another student? (y/n): ").lower()
        if cont != 'y':
            print("Exiting GPA Calculator. Goodbye!")
            break

