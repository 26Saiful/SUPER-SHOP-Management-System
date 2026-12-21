# LIST: Store multiple student records
students_dic = [
    {
        "id": "101",
        "name": "Britol",
        "age": 10,
        "department": "Biscuit",
        "marks": 100
    },
    {
        "id": "102",
        "name": "Belifull",
        "age": 15,
        "department": "Heir Oil",
        "marks": 92
    },
    {
        "id": "103",
        "name": "Soyabin",
        "age": 15,
        "department": "Oil",
        "marks": 250
    }
]

# Fixed message for missing data
DEFAULT_MESSAGE = "Product Not Available"

# FUNCTION: Find student by ID
def find_student(product_id):
    for student in students_dic:
        if student["id"].lower() == product_id.lower():
            return student

    return None

# FUNCTION + TUPLE: Return fixed identity information
def get_student_identity(student):
    return (student["id"], student["name"])