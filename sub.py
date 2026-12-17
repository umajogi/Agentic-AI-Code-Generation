try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    result = num1 - num2
    print(f"{result:.2f}")
except ValueError:
    print("Invalid input. Please enter numeric values.")