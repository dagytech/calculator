def add_numbers():
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    print("Choose an operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulo")

    choice = input("Enter 1/2/3/4/5: ")
    if choice == "1":
        return num1 + num2
    elif choice == "2":
        return num1 - num2
    elif choice == "3":
        return num1 * num2
    elif choice == "4":
        if num2 == 0:
            return "Error: Cannot divide by zero"
        return num1 / num2
    elif choice == "5":
        if num2 == 0:
            return "Error: Cannot modulo by zero"
        return num1 % num2
    else:
        return "Invalid operation selected"

result = add_numbers()
print("Result:", result)

