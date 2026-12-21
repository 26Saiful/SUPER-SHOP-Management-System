from data import students_dic, DEFAULT_MESSAGE, find_student, get_student_identity
# FUNCTION: Update student marks
def update_marks():
    product_id = input("Enter Product ID: ").strip()
    student = find_student(product_id)

    if student is None:
        print(DEFAULT_MESSAGE)
        return

    try:
        marks = float(input("Enter New Price (0-100000): "))

        if not 0 <= marks <= 100000:
            print("Price must be between 0 and 100000.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    student["marks"] = marks
    print("Price updated successfully!")