#import first #copy all data functions from the list first module into second module
'''
first.f1()
first.f2()
print(first.x)
print(first.y)'''

#from first import x,f2 # specificially copies x and f2 only

#f2()

#import first as f # this approach will be used whenever we import mutliple in a single module

#f.f1()
'''
from first import *

f1()
f2()
print(x)
x = 1000
print(x)'''

def f3():
    print(' I am f1 function from second module')

def f4():
    print('I am f4 function from second module')

def f1():
    print( 'I am f1 function from second module' )
    