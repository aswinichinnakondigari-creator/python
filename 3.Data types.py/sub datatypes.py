# DATA TYPES

#inttype
age=21
print(age) #21
print(type(age)) #<class 'int'>

#floattype
percentage=97.5
print(percentage) #97.5
print(type(percentage)) # <class 'float'>

#booltype
isActive=True
print(isActive) #True
print(type(isActive)) #<class 'bool'>

#complextype
c=10+5J
print(c) #(10+5j)
print(type(c)) #<class 'complex'>

#nonetype
result=None
print(result) #None
print(type(result)) #<class 'NoneType'>

#i need to read two number from user and perform summation of them
num1=int(input('enter 1st number:')) #num1=input('enter 1st number:') act as stirng to convert string to int int(input('enter 1st number:'))
print(num1)
num2=int(input('enter 2nd number:'))
res=num1+num2
print(res)

#sequence datatypes
#list

student_details=['chinni',20,9014694519,'python',99.5,True]
print(student_details) #['chinni', 20, 9014694519, 'python', 99.5, True]
print(type(student_details)) #<class 'list'>
#accesing individual elements
print(student_details[0])
print(student_details[-1])
print(student_details[2:4])
#check mutability/changebaility
student_details[1]=22
print(student_details)

nums=[10,20,10,30,40,10,50]
print(nums)
print(len(nums))