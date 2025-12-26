try:

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    op = input("Enter operator (+, -, *, /): ")


    if op == '+':
        result = num1 + num2

    elif op == '-':
        result = num1 - num2

    elif op == '*':
        result = num1 * num2

    elif op == '/':
        
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        result = num1 / num2

    else:
        raise ValueError("Invalid operator!")

    print("Result:", result)

except ValueError as ve:
    print("Error:", ve)

except ZeroDivisionError as zde:
    print("Error:", zde)

except Exception as e:
    print("Unexpected error:", e)
