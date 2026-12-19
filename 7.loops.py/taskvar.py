year = 2023


class Institute:
    Institute_name = "xyz"

    def __init__(self, name, age, course):
        # initialize name, age, course
        self.name = name
        self.age = age
        self.course = course

    def m2(self):
        # print name, age, course, institute_name, year inside the method
        print(f"Joined_year = {year}")
        print(f"Institute_name = {Institute.Institute_name}")
        print(f'student_name ="{self.name}"')
        print(f"Student_age = {self.age}")
        print(f"student_course={self.course}")


# create 2 objects
obj1 = Institute("ramesh", 23, "python")
obj2 = Institute("suresh", 22, "java")

# print object 1 values inside the method
obj1.m2()

# print object 2 object values outside of the class
# print(f"\nJoined_year = {year}")
# print(f"Institute_name = {Institute.Institute_name}")
# print(f'student_name ="{obj2.name}"')
# print(f"Student_age = {obj2.age}")
# print(f"student_course={obj2.course}")