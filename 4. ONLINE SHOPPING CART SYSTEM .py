# 4. ONLINE SHOPPING CART SYSTEM 
cart = {}
def add_item():
    item = input("Enter item name: ")
    price = float(input("Enter item price: "))
    cart[item] = price
    print(item, "added to cart.")
def remove_item():
    item = input("Enter item name to remove: ")
    if item in cart:
        del cart[item]
        print(item, "removed from cart.")
    else:
        print("Item not found in cart.")
def calculate_total():
    total = sum(cart.values())
    return total
def apply_discount(total):
    discount = 0.10 * total   
    final_amount = total - discount
    return final_amount
def main():
    while True:
        print("\n--- Shopping Cart Menu ---")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. View Total Bill")
        print("4. Apply Discount")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            add_item()
        elif choice == '2':
            remove_item()
        elif choice == '3':
            total = calculate_total()
            print("Total Bill: ₹", total)
        elif choice == '4':
            total = calculate_total()
            final_amount = apply_discount(total)
            print("Amount after discount: ₹", final_amount)
        elif choice == '5':
            print("Thank you for shopping!")
            break
        else:
            print("Invalid choice.")
main()