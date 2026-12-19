# First Task: Parent class with name and age
class Person:
    def details(self, name, age):
        print(f"Parent class: Name = {name}, Age = {age}")

class Student(Person):
    # Overriding the method
    def details(self, name, age):
        print(f"Child class: Name = {name}, Age = {age}")

# Call the method
p = Person()
p.details("Ravi", 40)

s = Student()
s.details("Arjun", 20)


# Second Task: Parent class with school_name
class School:
    def info(self, school_name):
        print(f"Parent class: School Name = {school_name}")

class ChildSchool(School):
    # Overriding the method
    def info(self, school_name):
        print(f"Child class: School Name = {school_name}")
        # Calling parent class method inside child class
        super().info(school_name)

# Call the method
sc = School()
sc.info("ABC High School")

cs = ChildSchool()
cs.info("XYZ International School")