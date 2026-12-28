from employee import add_employee, display_employees
from department import add_department, display_departments
from salary import calculate_salary

add_employee("Harshini", 101, 30000)
add_department("Data Science")

print("\nEmployee Details:")
display_employees()

print("\nDepartment Details:")
display_departments()

total = calculate_salary(30000, 5000)
print("\nTotal Salary:", total)