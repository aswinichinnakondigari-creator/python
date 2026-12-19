'''4. Dictionary -> It stores data in the form of key value pairs.
      keys must be unique and values can be duplicated
      we will use {} or dict() ton create dictionary'''           
"""
Dictionary CRUD  create ,read, update ,delete
"""


# creating the dict values
Student_details = {
    'name' : 'suresh',
    'reg no' : 101,
    'mob' :256378192,
    'course' :'python',
    100 : ' emergency num' # name :'ramesh'
}

print(Student_details)
print(type(Student_details))


# reading the dict values
# print course value python

print(Student_details['course'])
#print(Student_details['city'])
print(Student_details[100])

#updating or modify the value from dictionary

Student_details['mob'] = 5627827368
print(Student_details)

# adding new key value pair to an exsiting dict 

Student_details['city'] = 'banglore'
print(Student_details)


# get dict value using dict get method
print(Student_details.get('mob'))


# print all my keys
print(Student_details.values())

# 1.create empty dict for storing employe details
#  2. read the employee details from the keyboard such as 
ename, eage, esal,edpt, designation

# employee detalis put into employee dict
# display emp details






# 1. Create empty dict
employee = {}

# 2. Read employee details from keyboard
ename = input("Enter employee name: ")
eage = int(input("Enter employee age: "))
esal = float(input("Enter employee salary: "))
edpt = input("Enter employee department: ")
designation = input("Enter employee designation: ")

# 3. Put details into dictionary
employee["Name"] = ename
employee["Age"] = eage
employee["Salary"] = esal
employee["Department"] = edpt
employee["Designation"] = designation

# 4. Display employee details
print("\nEmployee Details:")
for key, value in employee.items():
    print(f"{key}: {value}")










