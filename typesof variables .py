"""
types of variables:
  1. Local variable  -> These are declared / created inside a function 
                         there are only accessible inside that function.
  2. Global variable -> These are declared / created outside a function
                       they can be accessed anywhere in the program.

"""
"""
globals() -> it is a  predefined function which is used to access global variables
 inside a function.

"""
x = 10 # global variable
y = 20 # global variable

def f1(a,b,c):
    x = 100 # local variable
    z = 200 # local variable
    print(a,b,c)
    print(z)
    print(x) # this willl print 100
    print(y)
    print(globals()['x']) # this will print 10

    f1(111,222,333)

    #print(globals())

    #print(y)