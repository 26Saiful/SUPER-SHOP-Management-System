from data import students_dic, DEFAULT_MESSAGE, find_student, get_student_identity
# FUNCTION: Display all students
def display_students():
    if not students_dic:
        print("No Product records available.")
        return

    print("\n========== Product LIST ==========")

    for student in students_dic:
        identity = get_student_identity(student)

        print(
            f"ID: {identity[0]} | "
            f"Name: {identity[1]} | "
            f"Catagory: "
            f"{student.get('department', DEFAULT_MESSAGE)} | "
            f"Price: {student.get('marks', DEFAULT_MESSAGE)}"
        )
