#Payroll Management System
employees = {}
def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    basic_salary = float(input("Enter Basic Salary: "))
    employees[emp_id] = {
        "name": name,
        "basic": basic_salary
    }
    print("Employee added successfully.")
def calculate_salary(basic, bonus=0, deduction=0):
    gross_salary = basic + bonus
    net_salary = gross_salary - deduction
    return net_salary
def generate_payroll_report():
    emp_id = input("Enter Employee ID: ")
    if emp_id in employees:
        bonus = float(input("Enter Bonus Amount: "))
        deduction = float(input("Enter Deduction Amount: "))
        basic = employees[emp_id]["basic"]
        net_salary = calculate_salary(basic, bonus, deduction)
        print("\n--- Payroll Report ---")
        print("Employee ID:", emp_id)
        print("Employee Name:", employees[emp_id]["name"])
        print("Basic Salary: ₹", basic)
        print("Bonus: ₹", bonus)
        print("Deductions: ₹", deduction)
        print("Net Salary: ₹", net_salary)
    else:
        print("Employee not found.")
def main():
    while True:
        print("\n--- Payroll Management Menu ---")
        print("1. Add Employee")
        print("2. Generate Payroll Report")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            add_employee()
        elif choice == '2':
            generate_payroll_report()
        elif choice == '3':
            print("Exiting Payroll System.")
            break
        else:
            print("Invalid choice.")
main()