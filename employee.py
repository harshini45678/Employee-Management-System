employees = []

def add_employee(name, employee_id, salary):
    employee = {
        "id": employee_id,
        "name": name,
        "salary": salary
    }
    employees.append(employee)
    print("Employee added successfully")

def display_employees():
    for employee in employees:
        print(employee)

def search_employee(employee_id):
    for employee in employees:
        if employee["id"] == employee_id:
            print(employee)
            return
    print("Employee not found")