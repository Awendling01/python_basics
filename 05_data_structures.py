"""
Python Basics - Data Structures
================================
Learn about lists, tuples, sets, and dictionaries in Python.
"""

# ============================================================================
# LISTS
# ============================================================================

print("--- Lists ---")

# Creating lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

print(f"Fruits: {fruits}")
print(f"Numbers: {numbers}")
print(f"Mixed: {mixed}")

# Accessing elements (0-indexed)
print(f"\nFirst fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")  # Negative indexing

# Slicing
print(f"First two numbers: {numbers[0:2]}")
print(f"Last three numbers: {numbers[-3:]}")

# Modifying lists
fruits[1] = "blueberry"  # Change element
print(f"Modified fruits: {fruits}")

# List methods
fruits.append("date")  # Add to end
print(f"After append: {fruits}")

fruits.insert(1, "avocado")  # Insert at position
print(f"After insert: {fruits}")

removed = fruits.pop()  # Remove and return last item
print(f"Removed: {removed}, List: {fruits}")

fruits.remove("apple")  # Remove specific item
print(f"After remove: {fruits}")

# List operations
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2  # Concatenation
print(f"\nCombined: {combined}")

repeated = list1 * 3  # Repetition
print(f"Repeated: {repeated}")

# Useful functions
numbers = [5, 2, 8, 1, 9]
print(f"\nNumbers: {numbers}")
print(f"Length: {len(numbers)}")
print(f"Max: {max(numbers)}")
print(f"Min: {min(numbers)}")
print(f"Sum: {sum(numbers)}")
print(f"Sorted: {sorted(numbers)}")

# Sorting
numbers.sort()  # Sort in place
print(f"After sort(): {numbers}")

numbers.reverse()  # Reverse in place
print(f"After reverse(): {numbers}")

# List comprehension (covered in control flow)
squares = [x**2 for x in range(1, 6)]
print(f"\nSquares: {squares}")

# ============================================================================
# TUPLES
# ============================================================================

print("\n--- Tuples ---")

# Creating tuples (immutable - cannot be changed)
coordinates = (10, 20)
person = ("Alice", 30, "Engineer")
single_tuple = (42,)  # Note the comma for single-element tuple

print(f"Coordinates: {coordinates}")
print(f"Person: {person}")

# Accessing elements (same as lists)
print(f"X: {coordinates[0]}, Y: {coordinates[1]}")

# Unpacking
name, age, job = person
print(f"\nName: {name}, Age: {age}, Job: {job}")

# Tuples are immutable
# coordinates[0] = 15  # This would cause an error!

# But you can create a new tuple
new_coordinates = (15, 25)
print(f"New coordinates: {new_coordinates}")

# Tuple methods (limited because immutable)
numbers_tuple = (1, 2, 3, 2, 4, 2)
print(f"\nNumbers tuple: {numbers_tuple}")
print(f"Count of 2: {numbers_tuple.count(2)}")
print(f"Index of 3: {numbers_tuple.index(3)}")

# ============================================================================
# SETS
# ============================================================================

print("\n--- Sets ---")

# Creating sets (unordered, unique elements)
fruits_set = {"apple", "banana", "cherry"}
numbers_set = {1, 2, 3, 4, 5}

print(f"Fruits set: {fruits_set}")
print(f"Numbers set: {numbers_set}")

# Sets automatically remove duplicates
duplicates = {1, 2, 2, 3, 3, 3, 4}
print(f"Set with duplicates removed: {duplicates}")

# Adding and removing
fruits_set.add("date")
print(f"After add: {fruits_set}")

fruits_set.remove("banana")  # Raises error if not found
print(f"After remove: {fruits_set}")

fruits_set.discard("grape")  # Doesn't raise error if not found

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(f"\nSet 1: {set1}")
print(f"Set 2: {set2}")
print(f"Union: {set1 | set2}")  # or set1.union(set2)
print(f"Intersection: {set1 & set2}")  # or set1.intersection(set2)
print(f"Difference: {set1 - set2}")  # or set1.difference(set2)
print(f"Symmetric Difference: {set1 ^ set2}")  # or set1.symmetric_difference(set2)

# Membership testing (fast in sets)
print(f"Is 3 in set1? {3 in set1}")

# ============================================================================
# DICTIONARIES
# ============================================================================

print("\n--- Dictionaries ---")

# Creating dictionaries (key-value pairs)
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "job": "Engineer"
}

print(f"Person: {person}")

# Accessing values
print(f"\nName: {person['name']}")
print(f"Age: {person.get('age')}")  # Safer - returns None if key doesn't exist
print(f"Country: {person.get('country', 'USA')}")  # Default value

# Modifying dictionaries
person["age"] = 31  # Update value
person["email"] = "alice@example.com"  # Add new key-value
print(f"Updated person: {person}")

# Removing items
del person["email"]  # Delete key-value pair
print(f"After del: {person}")

removed_value = person.pop("job")  # Remove and return value
print(f"Removed: {removed_value}, Dict: {person}")

# Dictionary methods
person = {"name": "Bob", "age": 25, "city": "Boston"}

print(f"\nKeys: {person.keys()}")
print(f"Values: {person.values()}")
print(f"Items: {person.items()}")

# Iterating through dictionary
print("\nIterating through dictionary:")
for key, value in person.items():
    print(f"{key}: {value}")

# Dictionary comprehension
squares_dict = {x: x**2 for x in range(1, 6)}
print(f"\nSquares dict: {squares_dict}")

# Nested dictionaries
users = {
    "user1": {"name": "Alice", "age": 30},
    "user2": {"name": "Bob", "age": 25},
    "user3": {"name": "Charlie", "age": 35}
}

print(f"\nUsers: {users}")
print(f"User1 name: {users['user1']['name']}")

# ============================================================================
# CHOOSING THE RIGHT DATA STRUCTURE
# ============================================================================

print("\n--- Choosing the Right Data Structure ---")
print("""
LIST: Use when you need:
  - Ordered collection
  - Duplicates allowed
  - Mutable (can change)
  - Access by index

TUPLE: Use when you need:
  - Ordered collection
  - Immutable (cannot change)
  - Slightly faster than lists
  - Can be used as dictionary keys

SET: Use when you need:
  - Unique elements only
  - Fast membership testing
  - Mathematical set operations
  - Order doesn't matter

DICTIONARY: Use when you need:
  - Key-value pairs
  - Fast lookup by key
  - Associate data with labels
  - Mutable
""")

# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Shopping list
# TODO: Create a shopping list (list)
# Add 5 items, remove one, print the final list

# Exercise 2: Student database
# TODO: Create a dictionary for a student with:
# name, age, grades (list of numbers), courses (list of strings)
# Calculate and add the average grade to the dictionary

# Exercise 3: Remove duplicates
# TODO: Given a list with duplicates, use a set to remove them
numbers_with_dupes = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]

# Exercise 4: Word frequency
# TODO: Count how many times each word appears in a sentence
sentence = "the cat in the hat came back and the cat sat"
# Hint: Use a dictionary

# Exercise 5: Merge dictionaries
# TODO: Merge two dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

# Exercise 6: Common elements
# TODO: Find common elements between two lists using sets
list_a = [1, 2, 3, 4, 5]
list_b = [4, 5, 6, 7, 8]

# Exercise 7: Phone book
# TODO: Create a phone book dictionary
# Add functions to: add contact, search contact, delete contact, list all

print("\n✅ Great job! Move on to 06_file_handling.py")
