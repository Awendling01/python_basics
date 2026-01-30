"""
Python Basics - Variables and Data Types
=========================================
Learn about variables, data types, and type conversion in Python.
"""

# ============================================================================
# VARIABLES
# ============================================================================
# Variables are containers for storing data
# Python is dynamically typed - no need to declare variable types

name = "Alice"
age = 25
height = 5.6
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)

# ============================================================================
# DATA TYPES
# ============================================================================

# 1. STRINGS (str) - Text data
greeting = "Hello, World!"
message = 'Single quotes work too'
multiline = """This is a
multiline string"""

print("\n--- Strings ---")
print(greeting)
print(greeting[0])  # First character: H
print(greeting[0:5])  # Slice: Hello
print(greeting.upper())  # HELLO, WORLD!
print(greeting.lower())  # hello, world!
print(len(greeting))  # Length: 13

# String formatting
name = "Bob"
age = 30
print(f"My name is {name} and I'm {age} years old")  # f-string (recommended)
print("My name is {} and I'm {} years old".format(name, age))  # .format()

# 2. NUMBERS
# Integers (int) - whole numbers
x = 10
y = -5
big_num = 1000000

# Floats (float) - decimal numbers
pi = 3.14159
temperature = -5.5

# Complex numbers
complex_num = 3 + 4j

print("\n--- Numbers ---")
print("Integer:", x)
print("Float:", pi)
print("Complex:", complex_num)

# 3. BOOLEAN (bool) - True or False
is_sunny = True
is_raining = False

print("\n--- Booleans ---")
print("Is sunny?", is_sunny)
print("Is raining?", is_raining)

# 4. NONE TYPE - Represents absence of value
result = None
print("\n--- None ---")
print("Result:", result)

# ============================================================================
# TYPE CHECKING AND CONVERSION
# ============================================================================

print("\n--- Type Checking ---")
print(type(name))  # <class 'str'>
print(type(age))  # <class 'int'>
print(type(pi))  # <class 'float'>
print(type(is_student))  # <class 'bool'>

# Type Conversion
print("\n--- Type Conversion ---")
num_str = "123"
num_int = int(num_str)  # String to integer
print(f"String '{num_str}' to int: {num_int}")

float_num = float("3.14")  # String to float
print(f"String '3.14' to float: {float_num}")

int_to_str = str(456)  # Integer to string
print(f"Integer 456 to string: '{int_to_str}'")

# ============================================================================
# INPUT FROM USER
# ============================================================================

# Uncomment to try user input
# user_name = input("What's your name? ")
# print(f"Hello, {user_name}!")

# user_age = int(input("How old are you? "))
# print(f"You are {user_age} years old")

# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Create variables for your information
# TODO: Create variables for your name, age, city, and favorite color
# Then print them using an f-string

# Exercise 2: String manipulation
# TODO: Create a string with your full name
# Print: length, uppercase version, first 3 characters

# Exercise 3: Type conversion
# TODO: Create a string "98.6" (body temperature)
# Convert it to float, add 1.0, and print the result

# Exercise 4: Calculate
# TODO: Create variables for length and width of a rectangle
# Calculate and print the area and perimeter

print("\n✅ Great job! Move on to 02_operators.py")
