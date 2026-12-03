"""
Assignment 1 - Question 37
Write a program to create a dictionary containing five countries and their capitals.
"""

capitals = {
    "India": "New Delhi",
    "France": "Paris",
    "Japan": "Tokyo",
    "Germany": "Berlin",
    "Italy": "Rome",
}
for country, cap in capitals.items():
    print(f"{country} -> {cap}")
