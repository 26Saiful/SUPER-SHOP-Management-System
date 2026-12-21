from data import students_dic, DEFAULT_MESSAGE, find_student, get_student_identity
# FUNCTION + SET: Show unique departments
def show_departments():
    if not students_dic:
        print("No catagory available.")
        return

    # SET: Automatically removes duplicates
    departments = {
        student["department"]
        for student in students_dic
        if student.get("department")
    }

    print("\nUnique Catagory:")

    for department in sorted(departments):
        print("-", department)
