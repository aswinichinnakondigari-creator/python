# a class having multiple methods with same name but with differnt parameters is called method overloading

class A:
    def f1(self,*x):# it is uses args concept in it
        print(x)

    def f1(self,x,y):
        print(x+y)

a = A()
a. f1(10,20) # working
#a. f1(10) # error its not support method overloading in python
# its used to archive impict and args and kwrags concept.


# python contains arbitary paramater which accepts any number of values



