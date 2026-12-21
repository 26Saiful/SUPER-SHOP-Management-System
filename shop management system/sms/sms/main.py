from data import students_dic,DEFAULT_MESSAGE,find_student,get_student_identity
from update import update_marks
from add import add_product
from delete import delete_student
from show import display_students
from department import show_departments
from report import generate_report
from search import search_student


# MAIN FUNCTION: Menu-driven program   new comments
def main():
    while True:
        print("\n" + "=" * 35)
        print("   Super Shop MANAGEMENT SYSTEM")
        print("=" * 35)
        print("1. Add Product")
        print("2. Search Product")
        print("3. Update price")
        print("4. Delete Product")
        print("5. Display All Product")
        print("6. Show catagory")
        print("7. Generate Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            search_student()
        elif choice == "3":
            update_marks()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            display_students()
        elif choice == "6":
            show_departments()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()
