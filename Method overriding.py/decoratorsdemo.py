# decarators allows to us to modify or change the behaveior of the methodd without modifiying the actual code of that method.
"""examples of predefined decarators:
@classmethod
@staticmethod

custom decarators:
1. calling one method from another method
2. passing method as a parameter to another method
3. nested method 
4. returning methods from another method

"""
"""#1. calling one method from another method
def m1():
    print("calling m1 method in m2 method")
def m2():
    m1()"""

# nested method  from another method
"""def m1():# outer function
    print("inside m1")
    def m2():#nested function
        print("inner method m2")
    return m2# returning the nested function
res=m1()#outer function call
res()# calling the returned ested function"""

# cutsom decara(tor:
"""def outer_decor(func):
    def inner_decor():
        print("*"*40)
        func()
        print("*"*40)
    return inner_decor

@outer_decor
def greeting():
        print("welcome to python")
   
greeting()"""

def outer_decor(func):
    def inner_decor(x,y):
        x = x.upper()
        y = y.upper()
        res = func(x,y)
    return inner_decor

def str_fun(x,y):
    return x,y

a = str_fun("hello good morning","everyone")
print(a)



def str_func(x):
    return x
a =str_func("HELLO GOOD MORNING EVERYONE")
print(a)
