
students = [
    {"name": "Ahmed", "grades": [80, 90, 70]},
    {"name": "Mona", "grades": [90, 85, 95]},
    {"name": "Ali", "grades": [70, 75, 80]}
]
for student in students:
    name = student["name"]
    grades = student["grades"]
    average = sum(grades) / len(grades)
    print("Name:", name)
    print("Average:", average)