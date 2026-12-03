"""
Assignment 1 - Question 14
Write a program to calculate simple interest using principal, rate and time.
"""

p = float(input("Enter principal: "))
r = float(input("Enter rate (%): "))
t = float(input("Enter time (years): "))
si = (p * r * t) / 100
print("Simple Interest =", si)
