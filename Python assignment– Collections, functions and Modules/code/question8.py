# example 1
def display_message():
    print("Hello, welcome to the world of mine!")
    
# example 2
def calculate_sum(a, b):
    total= a + b
    print("sum:", total)
calculate_sum(5, 10)

# example 3
square=lambda x: x**2
print("Square of 5:", square(5))

# example 4
calc=lambda a, b:(a+b, a*b)
print(calc(5, 10))   

# example 5
def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y): return x / y

num1 =int(input("Enter first number:"))
num2 =int(input("Enter second number:"))

print("Addition:", add(num1, num2))
print("Subtraction:", subtract(num1, num2))
print("Multiplication:", multiply(num1, num2))
print("Division:", divide(num1, num2))    