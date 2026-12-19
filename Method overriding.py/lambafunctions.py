"""
Lambda Function
It is an unnamed function which contains multiple parameters and single expression code 

syntax
variable_name = lambda par1,par2,par3...:expression

example
def method(num):      //How to write lambda function => method = lambda num: num*2
    return num*2

calling lambda function
x=method(10)
print(x)
"""
m1 = lambda x : x**2

# print(type(m1))      #<class 'function'>
res=m1(10)
print(res)

# Create a lambda function which accepts 2 numbers and returns product

m2 = lambda a,b : a * b
res = m2(10,20)
print(res)

# Create a lambda function to find biggest of two numbers
big = lambda n1,n2 : f'{n1} is biggest'  if n1 > n2 else f'{n2} is biggest'
print(big(100,200))

#when we use lambda function
# It is used to pass any function as a parameter to another function
                                                                                            # call by value and call by refernce
### Function callback:
    # passing function as argument to another function

def f1(fun):
    result = fun(100)       #function call of f2
    print(result)

# def f2(num):
#     return num * 2

# f2 = lambda num: num * 2

# f1(f2)

f1(lambda num : num * 2)

"""
lambda function - filter()
->filter is a predefined method which is used to filter the values based on conditiobn
->filter is expecting 
    a)Lambda function
    b)Original data list, tuple etc
"""

x = [10,11,12,13,14,15]
# Write logic to print only even numbers 
even = list(filter(lambda i : i % 2 == 0, x))
print(even)

# map() 
x = [100,200,300,400,500]

# Get 50% of the x list elements 

res = tuple(map(lambda i : i / 2, x))
print(res)

# There are many function which expects lambda function as arguments.