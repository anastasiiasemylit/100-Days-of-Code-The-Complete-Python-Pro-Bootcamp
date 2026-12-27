def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b

operations = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide
}
f_number = 0
result = 1
while True:
    if f_number != result:
        f_number = float(input("What's the first number?: "))
    operation = input("+\n-\n*\n/\nPick an operation: ")
    s_number = float(input("What's the second number?: "))
    operate = operations[operation]
    result = operate(f_number, s_number)
    print(f_number, operation, s_number, "=", result)
    restart = input(f"Type 'y' to continue calculating with {result}, or "
                    "type 'n' to start a new calculation: ")
    if restart == 'y':
        f_number = result