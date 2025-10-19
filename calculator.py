#create a mini calculator

num = int(input("Enter first number: "))
print(num)
calc = input("Enter operation (add, subtract, multiply, divide): ")
print(calc)
num1 = int(input("Enter second number: "))
print(num1)

def calculate(num, calc, num1):
    if calc.lower() == "add" or calc == "+":
        return num + num1
    elif calc.lower() == "subtract" or calc == "-":
        return num - num1
    elif calc.lower() == "multiply" or calc == "*":
        return num * num1
    elif calc.lower() == "divide" or calc == "/" or calc == "÷":
        if num1 != 0:
            return num / num1
        else:
            return "Error: Division by zero"
    else:
        return "Error: Invalid operation"

result = calculate(num, calc, num1)
print(f"{num} {calc} {num1} = {result}")
