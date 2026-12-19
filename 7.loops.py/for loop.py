"""
for loop -> is used to iteration the sequences
        it is used to execute  block of code for an given no.of times


syntax:
      for iterating_var in sequence_name:
          sataements(s)

"""
# for loop with list 

'''
x = [10,20,30,40,50]

for ele in x:
    print(ele)'''

'''
t = (100,200,300,400,500,600)


for i in t:
    print(i,end=' ')'''


# working with set

#s1 = {10,20,30,40,50,60,70,80,90,100}

#for e in s1:
 #   print(e, end=' ')

#woriking with string

# st = 'python loops examples'

#for ch in st:
#print(ch)

'''
1. want to display sequence elements in reverse
2.want to display sequence alternative elements
'''

nums = [10,11,12,13,14,15,16,17,18,19,20]
#o/p -> 20,19,....10

#for loop with range()
#numbers from 0 to 10

#for num in range(11):
 #   print(num)

#for pos in range (len(nums)):
 #   print(nums[pos],end=' ')

'''
for pos in range(len(nums)-1,-1,-1):
    print(nums[pos],end=' ')'''
'''
for i in range(0,len(nums),2):
    print(nums[i],end=' ')'''

"""
marks = [95,67,89,56,78,49]
1.calculate total obtained marks of the students ->434
2.display the percentage ->72.33
3.display the count of subjects which are less than 60 ->2
"""
'''marks = [95,67,89,56,78,49]
total = 0
cnt = 0

for score in marks:
    total +=score
    if score < 60:
        cnt +=1

print(f'total obatined marks is:{total}')
percentage = (total/600)*100
print(f'percentage  is :{percentage}')
print(f'no .of subjects required improvements:{cnt}')'''


#for  loop with dict:
'''
order ={
    'product_name':'puma shoe',
    'price':2999,
    'size':8,
    'colour':'blue',
    'type':'sports'
}

print(order)
print(order['product_name'])



#display order details using for loop

for product in order:
    print(product,'=',order[product])'''

#for key,value in order.item():
#    print(key, '=',value)

#nested for loop:
'''
nested for loop -> having for loop inside another for loop
'''

'''for i in range(1,11):# outer loop
    for j in range(1,11): # inside loop or nested loop
        print(f'{i}x{j}={i*j}')
        print()'''


# read a numbers form user and check it is prime or not

num = int(input('Enter a number:'))

for i in range(2,num):
    if num%1 != 0:
        print(' Not prime')
        break

else:
    print('prime')
    
















