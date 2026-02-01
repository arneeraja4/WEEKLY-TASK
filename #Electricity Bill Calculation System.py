#Electricity Bill Calculation System
def input_units():
    units = int(input("Enter units consumed: "))
    return units
def calculate_bill(units):
    bill = 0
    if units <= 100:
        bill = units * 1.5
    elif units <= 200:
        bill = (100 * 1.5) + (units - 100) * 2.5
    else:
        bill = (100 * 1.5) + (100 * 2.5) + (units - 200) * 4
    return bill
def generate_bill_summary():
    units = input_units()
    total_bill = calculate_bill(units)
    print("\n--- Electricity Bill Summary ---")
    print("Units Consumed:", units)
    print("Total Bill Amount: ₹", total_bill)
def main():
    while True:
        print("\n--- Electricity Billing Menu ---")
        print("1. Calculate Electricity Bill")
        print("2. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            generate_bill_summary()
        elif choice == '2':
            print("Exiting Electricity Billing System.")
            break
        else:
            print("Invalid choice.")
main()