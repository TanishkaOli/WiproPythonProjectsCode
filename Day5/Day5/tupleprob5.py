'''
Name   : Tanishka Oli  
ID     : 31254  
Date   : 18.07.2025  
Purpose: Group students by their course using dictionary in Python.
'''

data = [
    ("Math", "Bobby"), 
    ("Science", "Bablu"), 
    ("Math", "Pinky"), 
    ("Math", "Ram"),
    ("Science", "Chintu")
]

course_dict = {}

# Group students by course
for course, student in data:
    if course in course_dict:
        course_dict[course].append(student)
    else:
        course_dict[course] = [student]

# Print the grouped dictionary
for course, students in course_dict.items():
    print(course, ":", students)
