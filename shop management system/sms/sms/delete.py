from data import students_dic, DEFAULT_MESSAGE, find_student, get_student_identity
# FUNCTION: Delete student
def delete_student():
    product_id = input("Enter Product ID to delete: ").strip()
    student = find_student(product_id)

    if student is None:
        print(DEFAULT_MESSAGE)
        return

    students_dic.remove(student)
    print("Product deleted successfully!")
