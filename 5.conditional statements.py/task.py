# Section A: Basic if Statements

# Problem 1: Voting Eligibility
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")

# Problem 2: Discount Qualification
bill = float(input("Enter your total bill amount: "))
if bill > 100:
    print("You qualify for a 10% discount!")

# Section B: if-else Statements

# Problem 3: Password Length Validator
password = input("Enter a new password: ")
if len(password) >= 8:
    print("Password accepted.")
else:
    print("Password too short.")



# Problem 4: Pass or Fail
score = int(input("Enter your exam score (out of 100): "))
if score >= 50:
    print("Pass")
else:
    print("Fail")

# Problem 5: Positive or Negative Number
number = int(input("Enter an integer: "))
if number >= 0:
    print("Positive")
else:
    print("Negative")


# Problem 6: Grade Evaluator
percentage = int(input("Enter your percentage (0–100): "))
if percentage >= 90:
    print("Grade: A")
elif percentage >= 80:
    print("Grade: B")
elif percentage >= 70:
    print("Grade: C")
else:
    print("Grade: F")

# Problem 7: Traffic Light Simulator
color = input("Enter traffic light color (Red/Yellow/Green): ").lower()
if color == "red":
    print("Stop")
elif color == "yellow":
    print("Slow down")
elif color == "green":
    print("Go")
else:
    print("Invalid color")

# Problem 8: Number Comparison
first = int(input("Enter the first number: "))
second = int(input("Enter the second number: "))
if first > second:
    print("First number is greater.")
elif first < second:
    print("First number is smaller.")
else:
    print("Both numbers are equal.")






