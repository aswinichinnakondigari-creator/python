# Genertic exceptions:
# if we dont know the eception name and still if we want to handle that unkown  
# always generic excception should be at the end

try:
    x = int(input('enter x value'))
    print(x)

except NameError as e:
    print(e)

except:#generic except block
    print('something went wrong try again!!!')


