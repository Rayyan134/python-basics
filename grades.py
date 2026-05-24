"""

Mini project: script that stores 10 student grades in a list, calculates the average, finds highest/lowest, prints a neat summary.
"""

# Step 1: Create a list of student grades
grades = [85, 92, 78, 90, 88, 95, 80, 82, 91, 87]

# Step 2: Calculate the average grade
average_grade = sum(grades) / len(grades)

# Step 3: Find the highest and lowest grades
highest_grade = max(grades)
lowest_grade = min(grades)

# Step 4: Print a neat summary
print("Student Grades Summary")
print("----------------------")
print(f"Grades: {grades}")
print(f"Average Grade: {average_grade:.2f}")
print(f"Highest Grade: {highest_grade}")
print(f"Lowest Grade: {lowest_grade}")