"""
Python Basics - Control Flow
=============================
Learn about if statements, loops, and flow control.
"""

# ============================================================================
# IF STATEMENTS
# ============================================================================

print("--- If Statements ---")

age = 20

if age >= 18:
    print("You are an adult")

# If-else
temperature = 75

if temperature > 80:
    print("It's hot outside!")
else:
    print("The weather is nice")

# If-elif-else
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")

# Nested if statements
has_ticket = True
age = 15

if has_ticket:
    if age >= 18:
        print("Welcome to the adult movie!")
    else:
        print("Sorry, this movie is for adults only")
else:
    print("Please buy a ticket first")

# ============================================================================
# FOR LOOPS
# ============================================================================

print("\n--- For Loops ---")

# Loop through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")

# Loop through a range
print("\nCounting to 5:")
for i in range(1, 6):  # range(start, stop)
    print(i)

# range with step
print("\nEven numbers from 0 to 10:")
for num in range(0, 11, 2):  # range(start, stop, step)
    print(num)

# Loop through string
print("\nLetters in PYTHON:")
for letter in "PYTHON":
    print(letter)

# Enumerate - get index and value
print("\nEnumerate example:")
colors = ["red", "green", "blue"]
for index, color in enumerate(colors):
    print(f"{index}: {color}")

# ============================================================================
# WHILE LOOPS
# ============================================================================

print("\n--- While Loops ---")

# Basic while loop
count = 1
print("Counting with while loop:")
while count <= 5:
    print(count)
    count += 1

# While with condition
password = ""
attempts = 0
max_attempts = 3

# Uncomment to try interactive version
# while password != "python123" and attempts < max_attempts:
#     password = input("Enter password: ")
#     attempts += 1
#     if password != "python123":
#         print(f"Wrong password! {max_attempts - attempts} attempts left")
# 
# if password == "python123":
#     print("Access granted!")
# else:
#     print("Access denied!")

# ============================================================================
# BREAK AND CONTINUE
# ============================================================================

print("\n--- Break and Continue ---")

# Break - exit loop early
print("Using break:")
for i in range(1, 11):
    if i == 5:
        print("Found 5! Breaking...")
        break
    print(i)

# Continue - skip current iteration
print("\nUsing continue (skip odd numbers):")
for i in range(1, 11):
    if i % 2 != 0:  # If odd
        continue
    print(i)

# ============================================================================
# PASS STATEMENT
# ============================================================================

print("\n--- Pass Statement ---")

# Pass is a placeholder when you need a statement but want to do nothing
for i in range(5):
    if i == 2:
        pass  # TODO: implement later
    else:
        print(i)

# ============================================================================
# LIST COMPREHENSION
# ============================================================================

print("\n--- List Comprehension ---")

# Create a list of squares
squares = [x**2 for x in range(1, 6)]
print(f"Squares: {squares}")

# With condition
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"Even squares: {even_squares}")

# Traditional way (for comparison)
even_squares_traditional = []
for x in range(1, 11):
    if x % 2 == 0:
        even_squares_traditional.append(x**2)
print(f"Even squares (traditional): {even_squares_traditional}")

# ============================================================================
# MATCH STATEMENT (Python 3.10+)
# ============================================================================

print("\n--- Match Statement ---")

def describe_number(num):
    match num:
        case 0:
            return "Zero"
        case 1:
            return "One"
        case 2:
            return "Two"
        case _:  # Default case
            return "Other number"

print(describe_number(1))
print(describe_number(5))

# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: FizzBuzz
# TODO: Print numbers from 1 to 20
# For multiples of 3, print "Fizz"
# For multiples of 5, print "Buzz"
# For multiples of both 3 and 5, print "FizzBuzz"
# Otherwise, print the number

# Exercise 2: Find the sum
# TODO: Calculate the sum of all numbers from 1 to 100
# Use a loop

# Exercise 3: Prime number checker
# TODO: Check if a number is prime
# A prime number is only divisible by 1 and itself
num_to_check = 17

# Exercise 4: Multiplication table
# TODO: Print multiplication table for 7 (from 7x1 to 7x10)

# Exercise 5: List filtering
# TODO: Given a list of numbers, create a new list with only positive numbers
numbers = [-5, 10, -3, 8, -1, 0, 15, -7]

# Exercise 6: Password validator
# TODO: Create a simple password validator
# Password must be at least 8 characters long
# Must contain at least one number
test_password = "python123"

print("\n✅ Great job! Move on to 04_functions.py")
