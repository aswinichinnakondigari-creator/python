"""class A:
    def __init__(self):
        print('I am Child const')
class B(A):
    #def __init__(self):
    #    print('I am Child const')
    pass 
class C(B):
     #def __init__(self):
     #    print('I am Child const')
     pass
b1 = C()"""

class vehicle:
    def __init__(self):
        self.type = type

class Bike(vehicle):
    def __init__(self,model,color,price):
        super().__init__('Two wheeler') # calling parent constructor
        self.model = model
        self.color = color
        self.price = price

B1 = Bike('BMW','White',400000)


def bike_info(self):
    print(B1.color)
    print(B1.price)
    print(B1.model)
    print(B1.type) # type is error in output because that type is non intialized in parent constructor. If we want to access the type.
                   #variable in child class then we have to call the parent constructor using super() method.

B1.bike_info()
# super () is a predefinedd method which is used to call immediate parent class onstructor or methods.
