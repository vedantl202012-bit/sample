# Buggy Calculator (for Bugzilla Demo)
# Version: 1.0

def calculator():
    print("---- Simple Calculator ----")

    try:
        num1 = float(input("Enter first number: "))
        sign = input("Enter operation (+, -, *, /, ^): ")
        num2 = float(input("Enter second number: "))

        # BUG 1: Typo in variable name (should be sign, not signe)
        if signe == '+':
            print(f"{num1} + {num2} = {num1 + num2}")

        elif sign == '-':
            print(f"{num1} - {num2} = {num1 - num2}")

        elif sign == '*':
            print(f"{num1} * {num2} = {num1 * num2}")

        elif sign == '/':
            # Exception Handling
            try:
                result = num1 / num2
                print(f"{num1} / {num2} = {result}")
            except ZeroDivisionError:
                print("Error: Cannot divide by zero ❌")

        elif sign == '^':
            # BUG 2: Missing implementation for power operation
            pass

        else:
            print("Invalid operator!")

    except ValueError:
        # BUG 3: Poor error message — not descriptive enough
        print("Error: Invalid input!")

calculator()

