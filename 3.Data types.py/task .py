# 1. Arithmetic operations on three numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

print("Addition:", a + b + c)
print("Subtraction:", a - b - c)
print("Multiplication:", a * b * c)
print("Division:", a / b / c)

# 2. Simple Interest
principal = float(input("Enter principal: "))
time = float(input("Enter time: "))
rate = float(input("Enter rate: "))

simple_interest = (principal * time * rate) / 100
print("Simple Interest:", simple_interest)

# 3. Area and Perimeter of Rectangle
length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

area = length * breadth
perimeter = 2 * (length + breadth)

print("Area of Rectangle:", area)
print("Perimeter of Rectangle:", perimeter)

# 4. Area of Circle
radius = float(input("Enter radius: "))
pi = 3.14

area_circle = pi * radius ** 2
print("Area of Circle:", area_circle)