"""
Assignment 1 - Question 22
Write a program to display the data type of different variables using type().
"""

a = 10
b = 2.5
c = "text"
d = [1, 2]
e = (1, 2)
f = {1, 2}
g = {"k": "v"}
h = False
for v in (a, b, c, d, e, f, g, h):
    print(v, "is of type", type(v))
