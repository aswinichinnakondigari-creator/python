#generator is similar to noral function which is used to generate a sequence of values
#yeild is a keyword for retuning values
# we can use multipke yield for returning values
"""def m1():
    yield"Hello world"
    yield "This is a generator function."
    yield"It can yield multiple values."

res =m1()

print(res)
#for value in res:
 #   print(value)

print("Acess the values using next() function:" )
print(next(res))
print(next(res))
print(next(res))
print(next(res)) # this will raise stop iteration since there is no values in yeild"""


def counteer(x):

    while x>=0:
        yield x
        x-=1

num = counteer(500)
print(type(num))
## for i in num
##      print(i)

l =[i**2 for i in range(100000000000000000000000000000000)]
print(l)

print(next(l))
print(next(l))