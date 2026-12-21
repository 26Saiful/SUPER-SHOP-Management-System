from data import students_dic, DEFAULT_MESSAGE, find_student, get_student_identity
# FUNCTION: Search student
def search_student():
    product_id = input("Enter Product ID to search: ").strip()
    student = find_student(product_id)

    if student is None:
        print(DEFAULT_MESSAGE)
        return

    identity = get_student_identity(student)

    print("\n--- Product Found ---")
    print("ID:", identity[0])
    print("Name:", identity[1])
    print("Discount Price:", student.get("age", DEFAULT_MESSAGE))
    print("Catagory:",student.get("department", DEFAULT_MESSAGE))
    print("Price:", student.get("marks", DEFAULT_MESSAGE))
