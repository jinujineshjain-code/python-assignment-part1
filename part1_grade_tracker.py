# Part 1 - Python Basics & Control Flow
# Student Grade Tracker

# ============================================================
# TASK 1 - Data Parsing & Profile Cleaning (5 marks)
# ============================================================

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for student in raw_students:
    # Clean name - strip whitespace and convert to Title Case
    clean_name = student["name"].strip().title()

    # Convert roll from string to integer
    clean_roll = int(student["roll"])

    # Split marks_str by ", " and convert each element to integer
    clean_marks = [int(m.strip()) for m in student["marks_str"].split(",")]

    # Validate name - every word must contain only alphabetic characters
    words = clean_name.split()
    is_valid = all(word.isalpha() for word in words)

    if is_valid:
        print(f"✓ Valid name -> {clean_name}")
    else:
        print(f"✗ Invalid name -> {clean_name}")

    # Print formatted profile card
    print("=" * 32)
    print(f"Student : {clean_name}")
    print(f"Roll No : {clean_roll}")
    print(f"Marks   : {clean_marks}")
    print("=" * 32)
    print()

    cleaned_students.append({
        "name": clean_name,
        "roll": clean_roll,
        "marks": clean_marks
    })

# Print name of student with roll number 103 in ALL CAPS and lowercase
for student in cleaned_students:
    if student["roll"] == 103:
        print(f"Roll 103 in ALL CAPS : {student['name'].upper()}")
        print(f"Roll 103 in lowercase: {student['name'].lower()}")
        print()


# ============================================================
# TASK 2 - Marks Analysis Using Loops & Conditionals (8 marks)
# ============================================================

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

print("=" * 40)
print("TASK 2 - Marks Analysis")
print("=" * 40)

# Grade scheme
def get_grade(score):
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "F"

# 1. Print each subject with its marks and grade label using a for loop
for subject, mark in zip(subjects, marks):
    grade = get_grade(mark)
    print(f"{subject}: {mark} -> Grade: {grade}")

print()

# 2. Calculate and print total, average, highest and lowest scoring subject
total_marks   = sum(marks)
average_marks = round(total_marks / len(marks), 2)
highest_mark  = max(marks)
lowest_mark   = min(marks)
highest_subj  = subjects[marks.index(highest_mark)]
lowest_subj   = subjects[marks.index(lowest_mark)]

print(f"Total Marks       : {total_marks}")
print(f"Average Marks     : {average_marks}")
print(f"Highest Subject   : {highest_subj} ({highest_mark})")
print(f"Lowest Subject    : {lowest_subj} ({lowest_mark})")
print()

# 3. While loop - simulate marks-entry system for adding new subjects
new_subjects = []
print("Add new subjects (type 'done' to stop):")

while True:
    subject_input = input("Enter subject name (or 'done' to stop): ").strip()
    if subject_input.lower() == "done":
        break

    mark_input = input(f"Enter marks for {subject_input} (0-100): ").strip()

    # Handle invalid marks - non-numeric or out of range
    try:
        new_mark = int(mark_input)
        if new_mark < 0 or new_mark > 100:
            print("Warning: Marks must be between 0 and 100. Entry not added.")
        else:
            new_subjects.append((subject_input, new_mark))
            print(f"Added: {subject_input} -> {new_mark}")
    except ValueError:
        print("Warning: Invalid input. Please enter a numeric value. Entry not added.")

# Print how many new subjects were added and the updated average
all_marks = marks + [m for _, m in new_subjects]
print(f"\nNew subjects added : {len(new_subjects)}")
print(f"Updated Average    : {round(sum(all_marks) / len(all_marks), 2)}")
print()


# ============================================================
# TASK 3 - Class Performance Summary (7 marks)
# ============================================================

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("=" * 42)
print("TASK 3 - Class Performance Summary")
print("=" * 42)

results = []

for name, student_marks in class_data:
    avg    = round(sum(student_marks) / len(student_marks), 2)
    status = "Pass" if avg >= 60 else "Fail"
    results.append((name, avg, status))

# Print formatted class report matching required output exactly
print(f"{'Name':<18} | {'Average':>7} | {'Status'}")
print("-" * 42)
for name, avg, status in results:
    print(f"{name:<18} | {avg:>7} | {status}")

print()

# Count passed and failed
passed = [r for r in results if r[2] == "Pass"]
failed = [r for r in results if r[2] == "Fail"]
print(f"Students Passed : {len(passed)}")
print(f"Students Failed : {len(failed)}")

# Class topper
topper = max(results, key=lambda x: x[1])
print(f"Class Topper    : {topper[0]} ({topper[1]})")

# Class average - average of all five students averages
class_avg = round(sum(r[1] for r in results) / len(results), 2)
print(f"Class Average   : {class_avg}")
print()


# ============================================================
# TASK 4 - String Manipulation Utility (5 marks)
# ============================================================

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

print("=" * 42)
print("TASK 4 - String Manipulation Utility")
print("=" * 42)

# 1. Strip leading and trailing whitespace - store as clean_essay
clean_essay = essay.strip()
print(f"Stripped Essay:\n{clean_essay}\n")

# 2. Convert clean_essay to Title Case and print it
title_essay = clean_essay.title()
print(f"Title Case:\n{title_essay}\n")

# 3. Count how many times "python" appears in clean_essay (case-insensitive)
python_count = clean_essay.count("python")
print(f"Count of 'python': {python_count}\n")

# 4. Replace every occurrence of "python" with "Python 🐍" and print
replaced_essay = clean_essay.replace("python", "Python 🐍")
print(f"After Replacement:\n{replaced_essay}\n")

# 5. Split clean_essay into individual sentences by splitting on ". "
sentences = clean_essay.split(". ")

# 6. Print each sentence numbered from 1, add "." if it doesn't already end with one
print("Numbered Sentences:")
for i, sentence in enumerate(sentences, start=1):
    sentence = sentence.strip()
    if not sentence.endswith("."):
        sentence += "."
    print(f"{i}. {sentence}")
