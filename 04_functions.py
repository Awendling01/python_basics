"""
Python Basics - Functions
==========================
Learn about defining and using functions in Python.
"""

# ============================================================================
# BASIC FUNCTIONS
# ============================================================================

print("--- Basic Functions ---")

# Define a simple function
def greet():
    print("Hello, World!")

# Call the function
greet()

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")
greet_person("Bob")

# Function with multiple parameters
def add_numbers(a, b):
    result = a + b
    print(f"{a} + {b} = {result}")

add_numbers(5, 3)

# ============================================================================
# RETURN VALUES
# ============================================================================

print("\n--- Return Values ---")

# Function that returns a value
def multiply(x, y):
    return x * y

result = multiply(4, 7)
print(f"Result: {result}")

# Multiple return values (returns a tuple)
def calculate(a, b):
    sum_result = a + b
    diff_result = a - b
    prod_result = a * b
    return sum_result, diff_result, prod_result

s, d, p = calculate(10, 5)
print(f"Sum: {s}, Difference: {d}, Product: {p}")

# ============================================================================
# DEFAULT PARAMETERS
# ============================================================================

print("\n--- Default Parameters ---")

def greet_with_title(name, title="Mr."):
    print(f"Hello, {title} {name}!")

greet_with_title("Smith")  # Uses default title
greet_with_title("Johnson", "Dr.")  # Overrides default

def power(base, exponent=2):
    return base ** exponent

print(f"5^2 = {power(5)}")  # Uses default exponent
print(f"2^5 = {power(2, 5)}")  # Custom exponent

# ============================================================================
# KEYWORD ARGUMENTS
# ============================================================================

print("\n--- Keyword Arguments ---")

def describe_pet(animal, name, age):
    print(f"I have a {animal} named {name} who is {age} years old")

# Positional arguments
describe_pet("dog", "Buddy", 3)

# Keyword arguments (order doesn't matter)
describe_pet(name="Whiskers", age=2, animal="cat")

# Mix of both
describe_pet("hamster", age=1, name="Fluffy")

# ============================================================================
# ARBITRARY ARGUMENTS (*args and **kwargs)
# ============================================================================

print("\n--- Arbitrary Arguments ---")

# *args - variable number of positional arguments
def sum_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(f"Sum: {sum_all(1, 2, 3)}")
print(f"Sum: {sum_all(10, 20, 30, 40, 50)}")

# **kwargs - variable number of keyword arguments
def print_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

print("\nPerson info:")
print_info(name="Alice", age=30, city="New York")

# Combined example
def make_pizza(size, *toppings, **details):
    print(f"\nMaking a {size}-inch pizza with:")
    for topping in toppings:
        print(f"  - {topping}")
    print("Details:")
    for key, value in details.items():
        print(f"  {key}: {value}")

make_pizza(12, "pepperoni", "mushrooms", "olives", 
           crust="thin", sauce="spicy")

# ============================================================================
# DOCSTRINGS
# ============================================================================

print("\n--- Docstrings ---")

def calculate_area(length, width):
    """
    Calculate the area of a rectangle.
    
    Parameters:
        length (float): The length of the rectangle
        width (float): The width of the rectangle
    
    Returns:
        float: The area of the rectangle
    """
    return length * width

# Access docstring
print(calculate_area.__doc__)
area = calculate_area(5, 3)
print(f"Area: {area}")

# ============================================================================
# LAMBDA FUNCTIONS
# ============================================================================

print("\n--- Lambda Functions ---")

# Lambda - small anonymous functions
square = lambda x: x ** 2
print(f"Square of 5: {square(5)}")

# Lambda with multiple arguments
add = lambda a, b: a + b
print(f"10 + 5 = {add(10, 5)}")

# Common use: with map, filter, sorted
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(f"Squared: {squared}")

# Filter even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {evens}")

# ============================================================================
# SCOPE
# ============================================================================

print("\n--- Scope ---")

# Global variable
global_var = "I'm global"

def scope_demo():
    # Local variable
    local_var = "I'm local"
    print(f"Inside function: {global_var}")
    print(f"Inside function: {local_var}")

scope_demo()
print(f"Outside function: {global_var}")
# print(local_var)  # This would cause an error

# Modifying global variables
counter = 0

def increment():
    global counter  # Declare that we're using global variable
    counter += 1

increment()
increment()
print(f"Counter: {counter}")

# ============================================================================
# RECURSIVE FUNCTIONS
# ============================================================================

print("\n--- Recursive Functions ---")

def factorial(n):
    """Calculate factorial using recursion."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(f"5! = {factorial(5)}")

def fibonacci(n):
    """Get nth Fibonacci number."""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print("First 10 Fibonacci numbers:")
for i in range(10):
    print(fibonacci(i), end=" ")
print()

# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Temperature converter function
# TODO: Create a function that converts Celsius to Fahrenheit
# Formula: F = (C * 9/5) + 32

# Exercise 2: Is palindrome?
# TODO: Create a function that checks if a string is a palindrome
# (reads the same forwards and backwards)
# Example: "radar" is a palindrome

# Exercise 3: Find maximum
# TODO: Create a function that takes any number of arguments
# and returns the maximum value (don't use built-in max())

# Exercise 4: Count vowels
# TODO: Create a function that counts vowels in a string
# Vowels are: a, e, i, o, u

# Exercise 5: Calculator function
# TODO: Create a calculator function that takes two numbers
# and an operation (+, -, *, /) and returns the result

# Exercise 6: List statistics
# TODO: Create a function that takes a list of numbers
# and returns a dictionary with: min, max, average, sum

print("\n✅ Great job! Move on to 05_data_structures.py")
