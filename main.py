def add(a, b):
    return a + b


def multiply(a, b):
    return a * b

def subtract(a, b):
    return a - b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

number1 = 10
number2 = 5

print("Addition:", add(number1, number2))
print("Multiplication:", multiply(number1, number2))
print("Subtraction:", subtract(number1, number2))
print("Division:", divide(number1, number2))