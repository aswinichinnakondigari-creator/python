num = int(input('Enter a number:'))

# for i in range(2,num):
#     if num%i == 0:
#         print('Not prime')
#         break

# else:
#     print('Prime')

# write a program to find the prime numbers between 2 to 100 using nested for loop

for num in range(2,101):
    for i in range(2,num):
        if num%i == 0:
            break
    else:
        print(num)
        cnt += 1
print(f'Total prime numbers between 2 to 100: {cnt}')

# read  a number from user and print the  pattern as below
# i/p -> 5
"""
1
2 3
4 5 6 
7 8 9 10
11 12 13 14 15
"""

num = int(input('Enter a number:'))
for i in range(1,num+1):
    for j in range(1,i+1):
        print(j,end=' ')
        cnt += 1
    print()