'''numbers = [10, 20, 30, 40]
i = 0   # start index

while i < len(numbers):
    print(numbers[i], end="-")
    i += 1'''


'''values = (10, 20, 30, 40)
i = len(values) - 1   # start from last index

while i >= 0:
    print(values[i], end="-")
    i -= 1'''

'''
# 1. Print even numbers from 2 to 101
i = 2
while i <= 101:
    print(i, end=" ")
    i += 2

print("\n")

# 2. Print odd numbers from 1 to 100
i = 1
while i <= 100:
    print(i, end=" ")
    i += 2

print("\n")

# 3. Print characters from A to Z
i = ord('A')
while i <= ord('Z'):
    print(chr(i), end=" ")
    i += 1

print("\n")

# 4. Print characters from small z to small a
i = ord('z')
while i >= ord('a'):
    print(chr(i), end=" ")
    i -= 1

print("\n")

# 5. Print the 5 table in reverse order
i = 10
while i >= 1:
    print(f"5 * {i} = {5 * i}")
    i -= 1'''

'''# 1. Count the number of digits in a number using while loop
x = int(input("Enter a number: "))
count = 0
while x > 0:
    x //= 10   # remove last digit
    count += 1
print("Number of digits:", count)


# 2. Find the factorial of a number using while loop
y = int(input("Enter a number: "))
fact = 1
while y > 0:
    fact *= y
    y -= 1
print("Factorial:", fact)

# Example: input 5 → output 120'''

'''
elements = [10, 11, 12, 13, 15, 14, 16, 18, 17, 19, 20]

# 7. Print odd numbers
i = 0
while i < len(elements):
    if elements[i] % 2 != 0:
        print(elements[i], end=" ")
    i += 1
# Output: 11 13 15 17 19

print("\n")

# 8. Print sum of all elements
i = 0
total = 0
while i < len(elements):
    total += elements[i]
    i += 1
print("Sum of all elements:", total)
# Output: 165

print("\n")

# 9. Print sum of even numbers
i = 0
even_sum = 0
while i < len(elements):
    if elements[i] % 2 == 0:
        even_sum += elements[i]
    i += 1
print("Sum of even numbers:", even_sum)
# Output: 90

print("\n")

# 10. Print sum of odd numbers
i = 0
odd_sum = 0
while i < len(elements):
    if elements[i] % 2 != 0:
        odd_sum += elements[i]
    i += 1
print("Sum of odd numbers:", odd_sum)
# Output: 75

print("\n")

# 11. Print sum of even index position elements
i = 0
even_index_sum = 0
while i < len(elements):
    if i % 2 == 0:   # even index
        even_index_sum += elements[i]
    i += 1
print("Sum of even index position elements:", even_index_sum)
# Output: 90'''


'''
elements = [10, 11, 12, 13, 15, 14, 16, 18, 17, 19, 20]

# 11. Sum of odd index position elements
i = 0
odd_index_sum = 0
while i < len(elements):
    if i % 2 != 0:   # odd index
        odd_index_sum += elements[i]
    i += 1
print("Sum of odd index position elements:", odd_index_sum)


print("\n")

# 12. If element is even print "Besant" otherwise print element
i = 0
while i < len(elements):
    if elements[i] % 2 == 0:
        print("Besant", end=",")
    else:
        print(elements[i], end=",")
    i += 1


print("\n")

# 13. If element is odd print "hello" otherwise print element
i = 0
while i < len(elements):
    if elements[i] % 2 != 0:
        print("hello", end=",")
    else:
        print(elements[i], end=",")
    i += 1


print("\n")

# 14. If index position is odd print "hello" otherwise print element
i = 0
while i < len(elements):
    if i % 2 != 0:
        print("hello", end=",")
    else:
        print(elements[i], end=",")
    i += 1


print("\n")

# 15. If index position is even print "hii" otherwise print element
i = 0
while i < len(elements):
    if i % 2 == 0:
        print("hii", end=",")
    else:
        print(elements[i], end=",")
    i += 1'''
