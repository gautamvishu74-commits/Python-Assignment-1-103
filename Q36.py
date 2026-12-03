"""
Assignment 1 - Question 36
Write a program to create a dictionary containing student details such as roll number, name and marks.
"""

student = {"roll_no": 101, "name": "Amit", "marks": 88}
print(student)
for k, v in student.items():
    print(k, ":", v)
