"""
Assignment 1 - Question 15
Write a program to calculate the total and average of five subject marks.
"""

marks = [float(input(f"Enter marks of subject {i}: ")) for i in range(1, 6)]
total = sum(marks)
print("Total   =", total)
print("Average =", total / 5)
