 #method overriding:
 #having same method name in parent class and child class  and same number of parameters is called method overriding

#use of method overriding:
#it is used to change the behaviour of parent class method in child class"""

class A:
    def m1(self,x):
        print("I am parent m1")
        print(x)

class B(A):
    def m1(self,y):
        print("I am m1 inside child class")
        print(y)
        super().m1('ML')

b1 = B()

b1.m1("Gen AI")
  
