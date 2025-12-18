courses = {}  # course_id : {name, credit}

def register_course(course_id, name, credit):
    courses[course_id] = {
        "name": name,
        "credit": credit
    }

# ይህን ያስገቡ
def get_course(course_id):
    return courses.get(course_id)

def course_menu():
    print("\n--- COURSES ---")
    if not courses:
        print("No courses registered yet.")
    else:
        for cid, data in courses.items():
            print(f"{cid} : {data['name']} ({data['credit']} credit)")

    cid = input("\nEnter Course ID: ")
    name = input("Enter Course Name: ")
    credit = input("Enter Course Credit: ")
    register_course(cid, name, credit)
    print("Course registered successfully.")

