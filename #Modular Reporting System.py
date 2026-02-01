#Modular Reporting System
def sales_report():
    print("\n--- Sales Report ---")
    print("Total Sales: ₹50,000")
    print("Total Orders: 120")

def employee_report():
    print("\n--- Employee Report ---")
    print("Total Employees: 25")
    print("Active Employees: 23")

def inventory_report():
    print("\n--- Inventory Report ---")
    print("Available Items: 340")
    print("Out of Stock Items: 12")
def generate_report(report_function):
    report_function()
# Main function
def main():
    while True:
        print("\n--- Modular Reporting Menu ---")
        print("1. Sales Report")
        print("2. Employee Report")
        print("3. Inventory Report")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            generate_report(sales_report)
        elif choice == '2':
            generate_report(employee_report)
        elif choice == '3':
            generate_report(inventory_report)
        elif choice == '4':
            print("Exiting Reporting System.")
            break
        else:
            print("Invalid choice.")
main()