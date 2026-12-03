"""
Assignment 1 - Question 5
Write a program to demonstrate the use of valid and invalid Python identifiers.
"""

import keyword

names = ["age", "_count", "student1", "Total_Marks", "1name", "my-var", "class", "total marks", "@id"]
for n in names:
    if n.isidentifier() and not keyword.iskeyword(n):
        print(f"{n!r:15} -> valid identifier")
    else:
        print(f"{n!r:15} -> INVALID identifier")

# Valid identifiers used directly
student_name = "Amit"
_marks = 90
print(student_name, _marks)
# Invalid ones (would cause SyntaxError):
# 1name = 5      (starts with digit)
# my-var = 5     (contains hyphen)
# class = 5      (reserved keyword)
