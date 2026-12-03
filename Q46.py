"""
Assignment 1 - Question 46
Write a program to accept five subject marks from the user and display their total.
"""

total = 0
for i in range(1, 6):
    total += float(input(f"Enter marks for subject {i}: "))
print("Total marks =", total)
