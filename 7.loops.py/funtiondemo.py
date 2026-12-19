"""functios -> Functions are a way to organize code into reusable blocks.
               They allow you to define a set of instructions that can be executed whenever the function is called.
            Functions can take input parameters, perform operations, and return output values.  
Advantages of using functions:
             Code Reusability: Functions allow you to write a piece of code once and reuse it...  
              Modularity: Functions help break down complex problems into smaller, manageable tasks, making the code easier to understand and maintain.  
              Readability: Functions can improve code readability by providing meaningful names a[nd clear structure]."""


"""
syntax of a function:
def function_name(parameters):
# function body

"""


def greet(name):  # parameterized function
    print(f"Hello, {name}! Good Evening!")


greet("Bob")  # function call

def add_numbers(num1, num2):
    res = num1 + num2
    print(res)

n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

add_numbers(n1, n2) # function call


# read two numbers from user and find smallest number using function

def find_smallest(num1, num2):
    if num1 < num2:
        print(f"The smallest number is: {num1}")
    elif num2 < num1:
        print(f"The smallest number is: {num2}")
    else:
        print("Both numbers are equal.")

num1 = int(input('Enter the 1st number: '))
num2 = int(input('Enter the 2nd number: '))

find_smallest(num1, num2)
 # print (x,y,z)
# print(x,y,z)
# calc(10,20,'bengaluru')

# returning a value from the function
# we will be using return keyword
# create a function which takes 3 parameters and return biggest of three numbers

def find_biggest(num1, num2, num3):
    if num1 > num2 and num1 > num3:
        return num1
    elif num2 > num1 and num2 > num3:
        return num2
    else:
        return num3

biggest = find_biggest(100, 200, 300)
print(f"The biggest number is: {biggest}")


# Types of parameters in function
# There are mainly 5 types
# 1. Positional Parameter
# 2. Keyword Parameter
# 3. Default Parameter
# 4. Arbitrary variable length parameter (*args)
# 5. Keyworded arbitrary variable length parameter (**kwargs)


# 1. Positional Parameter - arguments are passed based on the position.
# i.e., first value will go to first parameter, second value goes to second, etc.

def f1(a, b, c):
    print(a, b, c)

f1(10, 20, 30)

# 2. Keyword Parameter -> while calling function arguments are passed using parameter names

def f1(a, b, c):
    print(a, b, c)

f1(c=10, a=20, b=30)

"""
 3. Default Parameter -> A function can have default value for the parameter.
 If caller does not pass the value for that default parameter,
 then default value will be considered
"""

#name = Raj , mob = 7690578690, email = raj@gmail.com, course = python
#name = Ram, mob = 7690578690, email = ram@gmail.com, course = Html


def counselling(name, mob, email, course="Python"):
    print(name, mob, email, course)

# Calling with all parameters
counselling("Raj", 7899592922, "raj@gmail.com", "Data Science")

# Calling without course (default will be used)
counselling("Ram", 9988765432, "ram@gmail.com")


"""
4. Arbitrary variable length parameter (*args)
- A function parameter can accept any number of arguments.
- args parameter is denoted by * before the parameter name.
"""

def f2(*a):
    print(a)

# Different calls with varying number of arguments
f2()                  # no arguments
f2(10)                # single argument
f2(10, 20)            # two arguments
f2(10, "Raj", True)   # multiple arguments with mixed types

"""
5. Keyworded arbitrary variable length parameter (**kwargs)
- A function parameter can accept any number of keyworded arguments.
- kwargs parameter is denoted by ** before the parameter name.
- Internal data type of kwargs parameter is dictionary.
"""

def f3(**kwargs):
    print(kwargs)
    print(type(kwargs))
    for k, v in kwargs.items():
        print(k, '=', v)

# Calling with keyword arguments
f3(name='Ashwath', mob=7899529292, email='ashubig75@gmail.com')

