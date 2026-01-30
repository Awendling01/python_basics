"""
Python Basics - Operators
==========================
Learn about arithmetic, comparison, logical, and assignment operators.
"""

# ============================================================================
# ARITHMETIC OPERATORS
# ============================================================================

print("--- Arithmetic Operators ---")
a = 10
b = 3

print(f"a = {a}, b = {b}")
print(f"Addition: a + b = {a + b}")
print(f"Subtraction: a - b = {a - b}")
print(f"Multiplication: a * b = {a * b}")
print(f"Division: a / b = {a / b}")  # Returns float
print(f"Floor Division: a // b = {a // b}")  # Returns integer (rounds down)
print(f"Modulus: a % b = {a % b}")  # Remainder
print(f"Exponentiation: a ** b = {a ** b}")  # Power

# ============================================================================
# COMPARISON OPERATORS
# ============================================================================

print("\n--- Comparison Operators ---")
x = 5
y = 10

print(f"x = {x}, y = {y}")
print(f"Equal: x == y is {x == y}")
print(f"Not equal: x != y is {x != y}")
print(f"Greater than: x > y is {x > y}")
print(f"Less than: x < y is {x < y}")
print(f"Greater or equal: x >= y is {x >= y}")
print(f"Less or equal: x <= y is {x <= y}")

# ============================================================================
# LOGICAL OPERATORS
# ============================================================================

print("\n--- Logical Operators ---")
is_sunny = True
is_warm = False

print(f"is_sunny = {is_sunny}, is_warm = {is_warm}")
print(f"AND: is_sunny and is_warm = {is_sunny and is_warm}")
print(f"OR: is_sunny or is_warm = {is_sunny or is_warm}")
print(f"NOT: not is_sunny = {not is_sunny}")

# Combining conditions
age = 25
has_license = True
print(f"\nage = {age}, has_license = {has_license}")
can_drive = age >= 18 and has_license
print(f"Can drive? {can_drive}")

# ============================================================================
# ASSIGNMENT OPERATORS
# ============================================================================

print("\n--- Assignment Operators ---")
num = 10
print(f"Initial value: {num}")

num += 5  # Same as: num = num + 5
print(f"After += 5: {num}")

num -= 3  # Same as: num = num - 3
print(f"After -= 3: {num}")

num *= 2  # Same as: num = num * 2
print(f"After *= 2: {num}")

num /= 4  # Same as: num = num / 4
print(f"After /= 4: {num}")

num //= 2  # Same as: num = num // 2
print(f"After //= 2: {num}")

num **= 3  # Same as: num = num ** 3
print(f"After **= 3: {num}")

# ============================================================================
# MEMBERSHIP OPERATORS
# ============================================================================

print("\n--- Membership Operators ---")
fruits = ["apple", "banana", "cherry"]
print(f"Fruits list: {fruits}")
print(f"'apple' in fruits: {'apple' in fruits}")
print(f"'grape' in fruits: {'grape' in fruits}")
print(f"'grape' not in fruits: {'grape' not in fruits}")

# Works with strings too
text = "Hello, World!"
print(f"\nText: '{text}'")
print(f"'Hello' in text: {'Hello' in text}")
print(f"'Python' in text: {'Python' in text}")

# ============================================================================
# IDENTITY OPERATORS
# ============================================================================

print("\n--- Identity Operators ---")
# 'is' checks if two variables point to the same object (not just equal values)
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(f"list1 = {list1}")
print(f"list2 = {list2}")
print(f"list3 = list1")
print(f"list1 == list2: {list1 == list2}")  # True (same values)
print(f"list1 is list2: {list1 is list2}")  # False (different objects)
print(f"list1 is list3: {list1 is list3}")  # True (same object)

# ============================================================================
# OPERATOR PRECEDENCE
# ============================================================================

print("\n--- Operator Precedence ---")
# Parentheses > Exponentiation > Multiplication/Division > Addition/Subtraction
result1 = 2 + 3 * 4
result2 = (2 + 3) * 4
print(f"2 + 3 * 4 = {result1}")
print(f"(2 + 3) * 4 = {result2}")

result3 = 2 ** 3 ** 2  # Right to left for exponentiation
print(f"2 ** 3 ** 2 = {result3}")  # 2^(3^2) = 2^9 = 512

# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Temperature converter
# TODO: Convert Celsius to Fahrenheit
# Formula: F = (C * 9/5) + 32
celsius = 25
# Calculate fahrenheit and print

# Exercise 2: Check eligibility
# TODO: A person can vote if they are 18 or older
# Create variables for age, print if they can vote

# Exercise 3: Even or odd
# TODO: Check if a number is even or odd using modulus operator
number = 17
# Print whether it's even or odd

# Exercise 4: Circle calculations
# TODO: Calculate area and circumference of a circle
# Area = π * r^2, Circumference = 2 * π * r
import math
radius = 5
# Calculate and print area and circumference

# Exercise 5: String checks
# TODO: Check if "Python" is in the sentence "I love Python programming"
# Also check if "Java" is NOT in the sentence

print("\n✅ Great job! Move on to 03_control_flow.py")
