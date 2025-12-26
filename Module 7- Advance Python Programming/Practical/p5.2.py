# Write a Python program to demonstrate handling multiple exceptions.

try:
    x = int(input("Enter a number: "))
    y = int(input("Enter another number: "))

    print("Division =", x / y)

    lst = [10, 20, 30]
    print(lst[5])         

except ZeroDivisionError:
    print("Error: You cannot divide by zero!")

except ValueError:
    print("Error: Invalid input, numbers only!")

except IndexError:
    print("Error: List index out of range!")

except Exception as e:
    print("Some other error occurred:", e)
