#INHERITANCE
"""
Types of inheritance 
constructor and inheritance 
super()
polymorphism

Inheritance
Acquiring properties from parent class to child class

parent cannot access child data but child can access parent data 

syntax
class A:
    pass
class B(A):
    pass
    
inheritance terminology 
parent class or super class or base class
child cals or subclass or derived class 

Types of Inheritance
=>Single level inheritance - one parent,one child
class A
    x=10
class B(A):
    print(A.x)
a=B()
=>Multi level inheritance
=>Multiple inheritance- multiple parent,single child
=>Hierarchical inheritance- single parent,multiple child
=>Hybrid or diamond inheritance-combination of hierarchical and multiple inheritances 
"""
# Single level inheritance
class A:
    def m1(self):
        print("I belongs to parent class")

class B(A):
    def m2(self):
        print("I belongs to child class")
b= B()
b.m1() #calling parent class method
b.m2() #calling child class method 

# Multi level inheritance
class A:
    def m1(self):
        print("I belongs to parent class")

class B(A):
    def m2(self):
        print("I belongs to child class")

class C(B):
    def m3(self):
        print("I belongs to C class")
# b= B()
# b.m1() #calling parent class method
# b.m2() #calling child class method
c=C()
c.m1()
c.m2()
c.m3()

# Multiple inheritance
class A:
    def m1(self):
        print("I belongs to parent class")

class B:
    def m2(self):
        print("I belongs to child class")

class C(A,B):
    def m3(self):
        print("I belongs to C class")
# b= B()
# b.m1() #calling parent class method
# b.m2() #calling child class method
c=C()
c.m1()
c.m2()
c.m3()