def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b

print("Basic Calculator")
print("Choose an operation: +, -, *, /")

while True:
    operation = input("\nOperation (or 'q' to quit): ")
    if operation.lower() == "q":
        print("Goodbye!")
        break
    if operation not in ["+", "-", "*", "/"]:
        print("Invalid operation.")
        continue
    try:
        first_number = float(input("First number: "))
        second_number = float(input("Second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        continue
    if operation == "+":
        result = add(first_number, second_number)
    elif operation == "-":
        result = subtract(first_number, second_number)
    elif operation == "*":
        result = multiply(first_number, second_number)
    else:
        result = divide(first_number, second_number)
    print("Result:", result)