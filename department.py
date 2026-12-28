departments = []

def add_department(department_name):
    departments.append(department_name)
    print("Department added successfully")

def display_departments():
    for department in departments:
        print(department)