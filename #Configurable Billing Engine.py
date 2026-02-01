#Configurable Billing Engine
def calculate_bill(amount, tax_function):
    tax = tax_function(amount)
    total_amount = amount + tax
    return total_amount, tax
def tax_region_a(amount):
    return amount * 0.05
def tax_region_b(amount):
    return amount * 0.12
def tax_region_c(amount):
    return amount * 0.18
def main():
    amount = float(input("Enter base amount: "))
    print("\nSelect Region:")
    print("1. Region A (5% Tax)")
    print("2. Region B (12% Tax)")
    print("3. Region C (18% Tax)")
    choice = input("Enter choice: ")
    if choice == '1':
        total, tax = calculate_bill(amount, tax_region_a)
    elif choice == '2':
        total, tax = calculate_bill(amount, tax_region_b)
    elif choice == '3':
        total, tax = calculate_bill(amount, tax_region_c)
    else:
        print("Invalid choice")
        return
    print("\n--- Bill Summary ---")
    print("Base Amount: ₹", amount)
    print("Tax Amount: ₹", tax)
    print("Total Payable Amount: ₹", total)
main()