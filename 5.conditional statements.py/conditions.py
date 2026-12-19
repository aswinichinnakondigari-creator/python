"""
conditional statements-> these are the block of code which are going to execute based
                             on the conditional specified.
                             i.e., if condition is true then condition block will excute otherwise
                             control will jump to next block of code to execute.
supported conditions in python

1. if
2. else
3. elif
4. nested if 
5. match case-> it will work python version >=3.10
"""

"""
if syntax:
  
   if condition /  expression :
        statement(s)

"""


x = 100


# checck x value is greater than 50, if it is so print x is greater than 50.

'''if  x > 50:
    print(f'x is greater than 50') 
    print(f'{x} is greater than 50') '''


#read a number from keyboard and check it is even or odd number

"""
else -> we can have zero or one else block for one if block

"""

'''num = int(input('enter a number:'))
if num % 2 == 0:
    print(f'{num} is even')
else:
    print(f'{num} is odd')'''


"""
elif -> we can have zero or more elif blocks for one if block
"""

# read a character from user and check it is a vowel or consonent
# aeiou -> print it is vowel
# otherwise -> priint consonant
'''
ch = input('enter a character:')

if  ch== 'a' or ch== 'A':
    print(f'{ch} is  vowel')
elif ch == 'e' or ch== 'E':
    print(f'{ch} is vowel')
elif ch == 'i' or ch== 'I':
    print(f'{ch} is vowel')
elif ch == 'o' or ch== 'O':
    print(f'{ch} is vowel')
elif ch == 'u' or ch== 'U':
    print(f'{ch} is vowel')

else:
    print(f'{ch} is consonant')'''


'''
4. nested conditions -> having one condition inside another condition is called nested condition.

#read a country name and age from the user and check whether the person is eligilible for voting or not.

'''
'''
country  = input('enter your country name: ')

if country in ['India', 'India', 'india']: #outer condition
    age = int(input('Enter your age: '))
    if age >= 18:# inner condition /nested condition
        print(f'you re eligible for voting in {country}')
    else:
        print(f'you are minor and not eligible for voting in {country}')
else:
    print(f'you are not an iindian citizen, hence not eligible for voting in {country}')'''


'''
5. match case -> it is a new feature introduced in python version >=3.10
              -> it is similar to switch case in other programming languages.

syntax:


'''

day_no = int(input('enter a day number:'))

match day_no:
    case 1:
        print('monday')
    case 2:
        print('tuesday')
    case 3:
        print('wednesday')
    case 4:
        print('thursday')
    case 5:
        print('friday')
    case 6:
        print('saturday')
    case 7:
        print('sunday')

"""
debugging -> it is a process of finding and fixing the errors in the program
           - it shows the prgramm execution flow.
           -it shows the variable value at each step of execution.
           - it helps to understand  the program logic written  by other developer.

"""
"""
take 3 numbers from user and print the maximum number using if else statements.

"""

num1 = int(input('enter first number:'))
num2 = int(input('enter second number:'))
num3 = int(input('enter third number:'))

if num1 >= num2 and num1 >= num3:
    print(f'{num1} is the maximum number')
elif num2 >= num1 and num2 >= num3:
    print(f'{num2} is the maimum number')
else:
    print(f'{num3} is the maximum number')





