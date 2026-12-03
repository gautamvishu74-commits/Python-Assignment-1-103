"""
Assignment 1 - Question 48
Write a program to demonstrate the use of print() with multiple variables and formatted output.
"""

name = "Amit"
age = 20
marks = 88.567
print("Name:", name, "Age:", age, "Marks:", marks)
print("Name: %s, Age: %d, Marks: %.2f" % (name, age, marks))
print("Name: {}, Age: {}, Marks: {:.2f}".format(name, age, marks))
print(f"Name: {name}, Age: {age}, Marks: {marks:.2f}")
print("a", "b", "c", sep="-", end="!\n")
