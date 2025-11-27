def show_list():
    print("\nSelect Operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

while True:
    # show menu
    show_list()

    choice = input("Enter your choice (1/2/3/4/5): ")

    if choice == '5':
        print("Exiting... Goodbye!")
        break  # stop the loop

    # take numbers
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # perform calculation
    if choice == '1':
        print("Result:", num1 + num2)

    elif choice == '2':
        print("Result:", num1 - num2)

    elif choice == '3':
        print("Result:", num1 * num2)

    elif choice == '4':
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error: Cannot divide by zero!")

    else:
        print("Invalid Choice! Please try again.")
