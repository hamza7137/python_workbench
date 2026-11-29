# Numpy

'''
What is NumPy?

NumPy is a Python library used for working with arrays.

It also has functions for working in domain of linear algebra, fourier transform, and matrices.

NumPy was created in 2005 by Travis Oliphant. It is an open source project and you can use it freely.

NumPy stands for Numerical Python.

Why Use NumPy?

In Python we have lists that serve the purpose of arrays, but they are slow to process.

NumPy aims to provide an array object that is up to 50x faster than traditional Python lists.

The array object in NumPy is called ndarray, it provides a lot of supporting functions that make working with 
ndarray very easy.

Arrays are very frequently used in data science, where speed and resources are very important.

Why is NumPy Faster Than Lists?

NumPy arrays are stored at one continuous place in memory unlike lists, so processes 
can access and manipulate them very efficiently.

This behavior is called locality of reference in computer science.

This is the main reason why NumPy is faster than lists. Also it is optimized to work with 
latest CPU architectures.
'''

import numpy as np

# --- Basic Array ---
values = [1, 2, 3, 4, 5]
arr = np.array(values)
print(arr)
print(type(arr))  # ndarray - N-Dimensional

# --- Array Operations ---
print(arr * 2)
print(arr ** 2)
print(arr + 10)

# --- Aggregate Functions ---

'''
Average = Sum of all elements / Number of elements
'''
print(np.mean(arr)) # Returns the average of the array elements.
print(np.sum(arr)) # Returns the sum of the array elements.
print(np.max(arr)) # Returns the largest array element.
print(np.min(arr)) # Returns the smallest array element.

# --- 2D Array (Matrix) ---
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(matrix.shape)
print(matrix[1][2])

# ============================================================
# Array Creation Functions
# ============================================================

# np.zeros() - creates an array filled with 0s
# Useful as a starting point before filling with real data
avenger_slots = np.zeros(5)
print("Empty avenger slots:", avenger_slots)

# np.ones() - creates an array filled with 1s
# All Avengers start with full health (1 = 100%)
avenger_health = np.ones(6)
print("Avenger health (full):", avenger_health)

# np.arange() - creates an array with a range of values (like Python's range())
# Mission numbers from 1 to 10
mission_numbers = np.arange(1, 11)
print("Mission numbers:", mission_numbers)

# np.arange() with a step
# Every 2nd mission is a high-priority mission
high_priority = np.arange(2, 11, 2)
print("High priority missions:", high_priority)

# np.linspace() - creates evenly spaced values between a start and end
# Iron Man's power output from 0% to 100% across 5 readings
power_readings = np.linspace(0, 100, 5)
print("Iron Man power readings:", power_readings)

# ============================================================
# Random Number Generation
# ============================================================

# np.random.seed() - fixes the random output so we get same results every run
# Useful when testing or sharing code with others
np.random.seed(42)

# np.random.randint() - random whole numbers between a range
# Simulate 6 Avengers' mission scores (out of 100)
mission_scores = np.random.randint(50, 101, size=6)
print("Avenger mission scores:", mission_scores)

# np.random.rand() - random decimal numbers between 0 and 1
# Simulate success probability for 5 missions
success_probability = np.random.rand(5)
print("Mission success probability:", success_probability)

# np.random.choice() - pick random items from an existing array
# Randomly assign a mission to 3 Avengers
avengers = np.array(
    ["Iron Man", "Thor", "Black Widow", "Hulk", "Captain America"])
mission_team = np.random.choice(avengers, size=3, replace=False)
print("Randomly selected mission team:", mission_team)