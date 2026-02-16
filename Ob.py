



class Calculator:

    
    def __init__(self):
        print("Calculator Object Created")

    
    def add(self, a, b):
        return a + b

    
    def subtract(self, a, b):
        return a - b

    
    def multiply(self, a, b):
        return a * b

    
    def divide(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"



print("Simple Calculator Using OOP")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = int(input("Enter your choice (1-4): "))

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))


obj = Calculator()

if choice == 1:
    print("Result:", obj.add(num1, num2))

elif choice == 2:
    print("Result:", obj.subtract(num1, num2))

elif choice == 3:
    print("Result:", obj.multiply(num1, num2))

elif choice == 4:
    print("Result:", obj.divide(num1, num2))

else:
    print("Invalid choice")

