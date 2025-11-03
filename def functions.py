# Assignment 2
# GradeBook Analyzer 
# Amrik Singh
#2501350058
#FSD Section b

import csv
import statistics



def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    marks = sorted(marks_dict.values())
    n = len(marks)
    mid = n // 2
    if n % 2 == 0:
        return (marks[mid - 1] + marks[mid]) / 2
    else:
        return marks[mid]


def find_max_score(marks_dict):
    name=max(marks, key=marks.get)
    print('Highest marks:',marks[name])
    print('topper name is:',name)

def find_min_score(marks_dict):
    return min(marks_dict.values())

def assign_grades(marks_dict):
    grades = {}
    for name, mark in marks_dict.items():
        if mark >= 90:
            grade = 'A'
        elif mark >= 80:
            grade = 'B'
        elif mark >= 70:
            grade = 'C'
        elif mark >= 60:
            grade = 'D'
        else:
            grade = 'F'
        grades[name] = grade
    return grades



def display_table(marks_dict, grades_dict):
    print("\nName\t\tMarks\tGrade")
    print("-" * 30)
    for name in marks_dict:
        print(f"{name:<15}{marks_dict[name]:<10}{grades_dict[name]}")

def load_csv(filename):
    marks = {}
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # skip header if present
        for row in reader:
            if len(row) >= 2:
                name, mark = row[0], float(row[1])
                marks[name] = mark
    return marks

# MAIN PROGRAM 
print("Welcome to GradeBook Analyzer")
print("1. Manual Entry")
print('2. Exit')

choice = input("Choose input method (1/2): ")

marks = {}

if choice == '1':
    n = int(input("Enter number of students: "))
    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        mark = float(input(f"Enter marks of {name}: "))
        marks[name] = mark

elif choice == 2:
    print("okay! Exiting...")
    exit()
else:
    print('invalid input')


# analysing marks to get topper max score min score median marks and average marks 
print("\n--- Analysis Results ---")
print(f"Average Marks: {calculate_average(marks):.2f}")
print(f"Median Marks: {calculate_median(marks):.2f}")
find_max_score(marks)
print(f"Lowest Marks: {find_min_score(marks)}")

grades = assign_grades(marks)
display_table(marks, grades)

# Distributing grades 
print("\n--- Grade Distribution ---")
for grade in ['A', 'B', 'C', 'D', 'F']:
    count = list(grades.values()).count(grade)
    print(f"{grade}: {count}")



print("\nThank you for using GradeBook Analyzer!")
