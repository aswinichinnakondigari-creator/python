# CONSTRUCTOR
# Constructor is used for initialising the object 
# Assigning data into object
"""
#Constructor is a special method which is used to store the data into an object or initialise data into object 
#Constructor has init method 
#Constructor is also known as init method 
#It is available for every class 
#whenever we create an object, constructor is called automatically

# ex:
class PythonDeveloper:
    def __init__(self):
        print("This method available for every class")
        print("This method is also known as constructor")
        print("This method will be called whenever we create an object")

one = PythonDeveloper()
two = PythonDeveloper()
three=PythonDeveloper()
#How many times object is created, that many times constructor will be executed
"""
#1
class PythonDeveloper:
    def __init__(self,name,dept,email):     #self will store the current object address
        print(f'name:{name} dept:{dept} email:{email}')

p1=PythonDeveloper("Ram","Development","ram@gmail.com")
p2=PythonDeveloper("Riya","Tester","riya@gmail.com")

#2
class PythonDeveloper:
    def __init__(self,name,dept,email):     #self will store the current object address
        #initialization
        self.name=name #Instance variable
        self.dept=dept #Instance variable
        self.email=email #Instance variable
        
    def display(self): #instance method
        print(f'name:{self.name} dept:{self.dept} email:{self.email}')

p1=PythonDeveloper("Ram","Development","ram@gmail.com")
p2=PythonDeveloper("Riya","Tester","riya@gmail.com")

p1.display()
p2.display()

