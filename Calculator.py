def calculate(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b if b != 0 else "Cannot divide by zero"
    return "Invalid operator"

while True:
    try:
        a = float(input("First number: "))
        op = input("Operator (+ - * /): ")
        b = float(input("Second number: "))
        print("Result:", calculate(a, op, b))
    except ValueError:
        print("Please enter a valid number")

    if input("Again? (y/n): ").lower() != "y":
        break
