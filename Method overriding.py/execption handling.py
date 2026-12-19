# during execution time progam will stop abruptly
#types of errors :
       #compile Time
       #run time
"""
complie time error:
     -it is also known as syntax errors
    - when we are writing code in pycharm if we are not following proper syyntax

run time error:
    - it is also knowm as logical errors

"""
try:
   a = int(input('Enter a value:'))
   b = int(input('Enter b value:'))
   print(a/b)
except:
   print('B value must be >0')
   print('hello')
   print('bye')




