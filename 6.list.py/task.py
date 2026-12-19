# Original tuple
Numbers = (10, 20, 30, 40, 50, 60, 70, 80, 90)

# 1. (10, 30, 50, 70, 90)
print(Numbers[0::2])

# 2. (20, 40, 60, 80)
print(Numbers[1::2])

# 3. (90, 70, 50, 30, 10)
print(Numbers[::-2])

# 4. (80, 60, 40, 20)
print(Numbers[-2::-2])

# 5. (20, 30, 40, 50)
print(Numbers[1:5])

# 6. Change 20 to "twenty"
# Tuples are immutable, so we convert to a list, modify, then convert back
temp_list = list(Numbers)
temp_list[1] = "twenty"
Numbers = tuple(temp_list)
print(Numbers)



# 1. Update elements in numbers list
numbers = [10, 20, 30, 40]
numbers = ["ten", "twenty", "thirty", "fourty"]
print(numbers)   # ["ten", "twenty", "thirty", "fourty"]

# 2. Positive and Negative Indexing
details = [1, "name", "place", "course"]

# Positive indexing (first and second elements)
print(details[0])   # 1
print(details[1])   # "name"

# Negative indexing (third and fourth elements)
print(details[-2])  # "place"
print(details[-1])  # "course"

# 3. Slicing Subjects list
Subjects = ["english", "mathematics", "science", "computers", "hindi"]

# Expected outputs
print(Subjects[0:3])       # ["english", "mathematics", "science"]
print(Subjects[1:4])       # ["mathematics", "science", "computers"]
print(Subjects[::-2])      # ["hindi", "computers", "science"]




# Original nested list
details = [
    ["ramesh", "suresh"],
    ["banglore", "hyderabad", "delhi"],
    [10, 20, 30, ["ten", "twenty", "thirty"]]
]

# 1. suresh
print(details[0][1])   # suresh

# 2. hyderabad
print(details[1][1])   # hyderabad

# 3. 30
print(details[2][2])   # 30

# 4. thirty
print(details[2][3][2])   # thirty

# 5. delhi
print(details[1][2])   # delhi

# 6. ramesh
print(details[0][0])   # ramesh

# 7. twenty
print(details[2][3][1])   # twenty

# 8. Change suresh to vignesh
details[0][1] = "vignesh"

# 9. Change delhi to varanasi
details[1][2] = "varanasi"

# Print updated details
print(details)