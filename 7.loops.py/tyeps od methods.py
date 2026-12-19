
"""
Types of methods
   => __init__method  - assign the data into object, call automatically by creating object 
   => instance method - which ever the method having self parameter , call using object variable 
   => class method    - refer to the class, called using class name 
   => static method   - call through class name
"""
class School:
   @classmethod
   def m2(cls):   #cls- class name and class address(indicate current class information)
      print("class method")
   @staticmethod
   def m3():
      print("static method")
#inside class method we can't access instance variable bcz there is no self keyword

class School:
   city ="Bangalore" #class variable

   def __init__(self,name):
         self.name=name

   def display(self): #instance method
      print(self)
      print(self.name)
      print(f'{School.city} This is from instance method')

   @classmethod
   def cm(cls):
      print(cls)
      print(f'{School.city} This is from class method')
      print(cls.city)

   @staticmethod
   def sm(x,y):
      res = x + y
      print(res)
      #can't access instance data 
      print(School.city)

s1=School("ABC school")
s1.display()
School.cm()
School.sm(10,20)

"""
instance method is slow bcz constructing object is slow ,require object reference
class method work faster than instance method 
among all the method static method is faster , bcz it is not depend on any part of the data 
"""