class Student:
    name = "Ravi"

# syntax for creating object:  obj_var = Classname()
# n no of objects can be created for a class 
s1 = Student()
print(s1.name)

s2 = Student()
print(s2.name)

# Creating and calling the methods:
class Doctor:
    def do_surgery(self):
        print('doing surgery')
doctorone = Doctor()
Doctor.do_surgery()

#self is a predefined keyword , when we are creating methods inside the 
#class python software supplies automatically , don't remove it 

class Student:
    def study(self,sub):
        print(f'Studying....{sub}')
    def take_exam(self,date,venue):
        print(f'Taking exam on {date} at {venue}')
s1=Student()
s1.study('python OOPS')
s1.take_exam('16-09-2026','Besant BTM')