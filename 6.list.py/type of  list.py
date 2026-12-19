# tuple 12-aug-2026
t=(10,20,30,40,50,10,20)
print(t)
print(type(t))
print(len(t))
#immatability / can not be changed
print(t[0])
#print[0]=100 #error (print[0]=100 TypeError: 'builtin_function_or_method' object does not support item assignment)


#set
s={10,20,30,40,50,10,20}
print(s) #{50, 20, 40, 10, 30}
print(type(s)) #<class 'set'>
print(len(s)) #5
#print(s[0]) #error - (print(s[0]) TypeError: 'set' object is not subscriptable))

#string
name='Besant Technologies'
print(name) #Besant Technologies
print(type(name)) #<class 'str'>
print(len(name)) #19
print(name[0]) #B
#name[0]='b' # error - name[0]='b' TypeError: 'str' object does not support item assignment


str1='Hello'
str2="python"
print(str1)#Hello
print(str2)#python
str3=str1+''+str2 #concantation
print(str3)

#range
#generate numbers from 0 to 100 using range fumction
num=range(101) # 0,1,2,3,4,...99,100 
print(num) # range(0, 101)
print(type(num)) 
print(type(num)) 

#generate numbers from 0 to 100 using range fumction using tuple 
num=tuple(range(101))# 0,1,2,3,4,...99,100 
print(num) # range(0, 101)
print(type(num)) 
print(type(num))


nums = tuple(range(5,51,3))
print(nums)


#generate numbers from 100 to 10 which are div by 5 using range function