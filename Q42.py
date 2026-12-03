"""
Assignment 1 - Question 42
Write a program to demonstrate the use of the id() function for different variables.
"""

a = 10
b = 10
c = 20
s1 = "hello"
s2 = "hello"
print("id(a) =", id(a))
print("id(b) =", id(b), "(same as a, same value)")
print("id(c) =", id(c))
print("id(s1) =", id(s1))
print("id(s2) =", id(s2))
l1 = [1, 2]
l2 = [1, 2]
print("id(l1) =", id(l1), "id(l2) =", id(l2), "(different objects)")
