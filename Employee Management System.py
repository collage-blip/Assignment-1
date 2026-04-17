# Step 1: Initial Employee Data
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Raj', 'age': 30, 'department': 'IT', 'salary': 60000}
}

# Step 3: Add Employee
def add_employee():
    try:
        emp_id = int(input("Enter Employee ID: "))

        if emp_id in employees:
            print("❌ Employee ID already exists! Try again.")
            return

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        employees[emp_id] = {
            'name': name,
            'age': age,
            'department': department,
            'salary': salary
        }

        print("✅ Employee added successfully!")

    except ValueError:
        print("❌ Invalid input! Please enter correct data.")

# Step 4: View Employees
def view_employees():
    if not employees:
        print("⚠ No employees available.")
        return

    print("\n--- Employee List ---")
    print("ID\tName\tAge\tDepartment\tSalary")
    print("-" * 50)

    for emp_id, details in employees.items():
        print(f"{emp_id}\t{details['name']}\t{details['age']}\t{details['department']}\t{details['salary']}")

# Step 5: Search Employee
def search_employee():
    try:
        emp_id = int(input("Enter Employee ID to search: "))

        if emp_id in employees:
            emp = employees[emp_id]
            print("\n✅ Employee Found:")
            print(f"Name: {emp['name']}")
            print(f"Age: {emp['age']}")
            print(f"Department: {emp['department']}")
            print(f"Salary: {emp['salary']}")
        else:
            print("❌ Employee not found.")

    except ValueError:
        print("❌ Invalid ID!")

# Step 2 & 6: Menu System
def main_menu():
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("🙏 Thank you for using EMS!")
            break
        else:
            print("❌ Invalid choice! Try again.")

# Run Program
main_menu()