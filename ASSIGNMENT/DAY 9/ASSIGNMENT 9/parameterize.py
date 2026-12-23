def calculate(a, b):
    print("Addition =", a + b)
    print("Subtraction =", a - b)
    print("Multiplication =", a * b)

    if b != 0:
        print("Division =", a / b)
    else:
        print("Division not possible")


num1 = int(input("Enter a Num 1: "))
num2 = int(input("Enter a Num 2: "))
calculate(num1, num2)

