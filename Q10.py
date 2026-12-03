"""
Assignment 1 - Question 10
Write a program to swap two variables without using a temporary variable.
"""

a = 10
b = 20
print("Before swap: a =", a, "b =", b)
a = a + b
b = a - b
a = a - b
print("After swap (arithmetic): a =", a, "b =", b)
a, b = b, a
print("After swap (tuple)     : a =", a, "b =", b)
