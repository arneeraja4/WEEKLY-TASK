# Calculator functions
def calculator():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    choice = input("Choose operation: ")
    if choice == '1':
        print("Result:", a + b)
    elif choice == '2':
        print("Result:", a - b)
    elif choice == '3':
        print("Result:", a * b)
    elif choice == '4':
        if b != 0:
            print("Result:", a / b)
        else:
            print("Division by zero not allowed")
    else:
        print("Invalid operation")
def string_operations():
    text = input("Enter a string: ")
    print("\n1. Convert to Uppercase")
    print("2. Convert to Lowercase")
    print("3. Reverse String")
    print("4. Find Length")
    choice = input("Choose operation: ")
    if choice == '1':
        print("Result:", text.upper())
    elif choice == '2':
        print("Result:", text.lower())
    elif choice == '3':
        print("Result:", text[::-1])
    elif choice == '4':
        print("Length:", len(text))
    else:
        print("Invalid choice")
def number_utilities():
    num = int(input("Enter a number: "))
    print("\n1. Check Even or Odd")
    print("2. Check Positive or Negative")
    print("3. Find Square")
    choice = input("Choose operation: ")
    if choice == '1':
        if num % 2 == 0:
            print("Even Number")
        else:
            print("Odd Number")
    elif choice == '2':
        if num > 0:
            print("Positive Number")
        elif num < 0:
            print("Negative Number")
        else:
            print("Zero")
    elif choice == '3':
        print("Square:", num * num)
    else:
        print("Invalid choice")
def main():
    while True:
        print("\n--- Utility Application Menu ---")
        print("1. Calculator")
        print("2. String Operations")
        print("3. Number Utilities")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            calculator()
        elif choice == '2':
            string_operations()
        elif choice == '3':
            number_utilities()
        elif choice == '4':
            print("Exiting Utility Application.")
            break
        else:
            print("Invalid choice")
main()