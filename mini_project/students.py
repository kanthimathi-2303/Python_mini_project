#!/usr/bin/env python3

'''
2.Write a Python script that analyzes a text file containing student grades and generates a comprehensive report. (7 marks)
Input CSV Format:
csv
StudentID,Name,Math,Physics,Chemistry,Biology
S001,Alice Johnson,85,90,88,92
S002,Bob Smith,78,82,75,80
S003,Carol White,92,88,95,90
S004,David Brown,70,68,72,75
Requirements:
    Read the CSV file
    Create a class Student to store each student's information
    Calculate individual student averages
    Generate a report showing: 
    Total number of students
    Class average for each subject
    Overall class average
    Top 3 students by overall average
    Students who scored above 90 in any subject
    Subject-wise highest and lowest scores
    Handle file not found exceptions
    Write formatted output to a text file
'''
import csv

class Student:
    def __init__(self, student_id, name, math, physics, chemistry, biology):
        self.student_id = student_id
        self.name = name
        self.math = float(math)
        self.physics = float(physics)
        self.chemistry = float(chemistry)
        self.biology = float(biology)

    def average(self):
        return (self.math + self.physics + self.chemistry + self.biology) / 4

students = []

try:
    with open("student_info.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            entry = Student(
                row["StudentID"],
                row["Name"],
                row["Math"],
                row["Physics"],
                row["Chemistry"],
                row["Biology"],
            )
            students.append(entry)

except FileNotFoundError:
    raise FileNotFoundError("student_info.csv file not found")

tot_students = len(students)

math_avg = sum(s.math for s in students) / tot_students
physics_avg = sum(s.physics for s in students) / tot_students
chemistry_avg = sum(s.chemistry for s in students) / tot_students
biology_avg = sum(s.biology for s in students) / tot_students

overall_class_avg = sum(s.average() for s in students) / tot_students

top_3 = sorted(students, key=lambda s: s.average(), reverse=True)[:3]

above_90 = [
    s for s in students
    if s.math > 90 or s.physics > 90 or s.chemistry > 90 or s.biology > 90
]

subjects = {
    "Math": [s.math for s in students],
    "Physics": [s.physics for s in students],
    "Chemistry": [s.chemistry for s in students],
    "Biology": [s.biology for s in students]
}

subject_stats = {}
for subject, marks in subjects.items():
    subject_stats[subject] = {
        "Highest": max(marks),
        "Lowest": min(marks)
    }

with open("report.txt", "w") as report:
    report.write("STUDENT PERFORMANCE REPORT\n")
    report.write("-"*40 + "\n\n")

    report.write(f"Total Students: {tot_students}\n\n")

    report.write("Class Average per Subject:\n")
    report.write(f"Math: {math_avg:.2f}\n")
    report.write(f"Physics: {physics_avg:.2f}\n")
    report.write(f"Chemistry: {chemistry_avg:.2f}\n")
    report.write(f"Biology: {biology_avg:.2f}\n\n")

    report.write(f"Overall Class Average: {overall_class_avg:.2f}\n\n")

    report.write("Top 3 Students:\n")
    for s in top_3:
        report.write(f"{s.name} - {s.average():.2f}\n")

    report.write("\nStudents Scoring Above 90 in Any Subject:\n")
    for s in above_90:
        report.write(f"{s.name}\n")

    report.write("\nSubject-wise Highest & Lowest Scores:\n")
    for subject, stats in subject_stats.items():
        report.write(f"{subject} - Highest: {stats['Highest']}, Lowest: {stats['Lowest']}\n")

print("Report generated successfully in report.txt")
    

