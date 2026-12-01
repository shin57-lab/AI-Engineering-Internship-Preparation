import random
import statistics
import datetime

grades = []

for i in range(1, 6):
    print(i)
    grade = int(input(f"Enter grade {i}: "))
    grades.append(grade)

print(f"Grades: {grades}")
average = statistics.mean(grades)

hight = max(grades)
lowest = min(grades)


message = ("Excellent!", "Good job!", "Keey ")

choocemessage = random.choice(message)

today = datetime.datetime.today()
report_today = today.strftime("%d-%m-%Y %H:%M:%S")


def finalReport():
    print("=" * 26)
    print(" " * 3 + "STUDENT GRADE REPORT" + " " * 3)
    print("=" * 26)
    print(f"\nGrades: {grades}")
    print(f"\nAverage: {average}")
    print(f"Highest: {hight}")
    print(f"Lowest: {lowest}")
    print(f"\nMessage: {choocemessage}")
    print(f"\nReport Generated: {report_today}")


finalReport()
