def add(a, b):
    return a + b


def multiply(a, b):
    return a * b

def add_and_multiply(a, b):
    sum_result = add(a, b)
    product_result = multiply(a, b)
    return sum_result, product_result

number1 = 10
number2 = 5

print("Addition:", add(number1, number2))
print("Multiplication:", multiply(number1, number2))
print("Addition and Multiplication:", add_and_multiply(number1, number2))