try:
    # Get the first number from the user
    a = float(input("Enter the first number: "))

    # Get the second number from the user
    b = float(input("Enter the second number: "))

    # Compare the two numbers and print the appropriate message
    if a > b:
        print("a is greater than b")
    elif b > a:
        print("b is greater than a")
    else:
        print("No one is greater (a and b are equal)")

except ValueError:
    print("Invalid input. Please enter numerical values.")