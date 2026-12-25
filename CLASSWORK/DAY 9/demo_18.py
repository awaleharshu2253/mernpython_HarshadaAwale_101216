
import maths
def fun1():
    

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    sum = maths.add(num1,num2)

    print(f"Addition = {sum}")

# fun1()

def fun2():

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    sum = maths.add(num1,num2)

    print(f"Addition = {sum}")

# fun2()

def fun3():
    import maths as m

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    sum = m.sub(num1,num2)

    print(f"Subtraction = {sum}")

# fun3()

def fun4():
    from maths import mul

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    mul = mul(num1,num2)

    print(f"Multiplication = {mul}")

# fun4()

def fun5():
    from maths import div as d

    num1 = int(input("Enter num1 = "))
    num2 = int(input("Enter num2 = "))

    div = d(num1,num2)

    print(f"Division = {div}")

fun5()