
subjects = []

total_marks = 0
total_gpa = 0
is_fail = False 

for i in range(6):
   
    subject_name = input("Enter subject name: ")
    marks = int(input("Enter subject marks: "))

    grade = ""
    gpa = 0.0

    if marks < 0 or marks > 100:
        print("Invalid Marks! Please enter marks between 0 and 100.")
        continue

    elif marks >= 80:
        grade = "A+"
        gpa = 5.0

    elif marks >= 70:
        grade = "A"
        gpa = 4.0

    elif marks >= 60:
        grade = "A-"
        gpa = 3.5

    elif marks >= 50:
        grade = "B"
        gpa = 3.0

    elif marks >= 40:
        grade = "C"
        gpa = 2.0

    elif marks >= 33:
        grade = "D"
        gpa = 1.0

    else:
        grade = "F"
        gpa = 0.0
        is_fail = True 

    subjects.append([subject_name, marks, grade, gpa])

    total_marks += marks
    total_gpa += gpa


print("\n" + "=" * 50)
print("                RESULT SHEET")
print("=" * 50)

print(f"{'Subject':<15}{'Marks':<10}{'Grade':<10}{'GPA'}")
print("-" * 50)

for subject in subjects:
    print(f"{subject[0]:<15}{subject[1]:<10}{subject[2]:<10}{subject[3]}")

print("-" * 50)

if is_fail:
    final_gpa = 0.00
else:
    final_gpa = total_gpa / len(subjects)

print(f"Total Marks : {total_marks}")
print(f"Total GPA : {final_gpa:.2f}")