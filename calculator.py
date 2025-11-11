history = []

def add(a, b):
    return a + b
def substract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        print("Error. Cannot divide by zero")
        return None
    else:
        return a /b
    
def modulus(a, b):
    if b ==0:
        print("Error cannot perform modulus by zero")
        return None
    else:
        return a % b

def get_number_input(prompt):
    while True:
        try:
          return float(input(prompt))
        except ValueError:
            print("invalid input! please enter a number.")
def update_history(num1, operation, num2, result):
    if result is not None:
        history.append(f"{num1} {operation} {num2} = {result}")

def display_history():
    if not history:
        print("No calculation yet.")
    else:
        print("\n--- Calculation History ---")
        for entry in history:
            print(entry)
        print("----------------\n")

def calculator():
    while True:
        print("\n===Python Calculator===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Modulus")
        print("6. View History")
        print("7. Exit")

        choice=input("Choose an operation (1-7)")

        if choice in["1","2","3","4","5"]:
            num1 = get_number_input("Enter first number:")
            num2 = get_number_input("Enter second number:")

            if choice == "1":
                result =add(num1, num2)
                operation="+"
            elif choice == "2":
                result=substract(num1, num2)
                operation ="-"
            elif choice == "3":
                result = multiply(num1, num2)
                operation ="*"
            elif choice == "4":
                result = divide(num1, num2)
                operation = "/"
            elif choice == "5":
                result = modulus(num1, num2)
                operation = "%"

            if result is not None:
                print(f"Result: {result}")
            update_history(num1, operation, num2, result)

        elif choice =="6":
            display_history()

        elif choice == "7":
            print("Exiting calculator.Goodbye!")
            break 
        else:
            print("Invalid choice. Please select from 1-7")

calculator()