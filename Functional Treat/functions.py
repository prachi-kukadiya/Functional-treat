marks = [90, 25, 80, 60, 54, 88, 67, 100, 91, 31, 43, 55, 77, 35, 58, 84, 34, 11, 49, 50]

print("Total Students:",len(marks))

print("Highest marks:",max(marks))

print("Lowest marks:",min(marks))

print("Average marks:",sum(marks)/20)

passed=0
failed=0

for mark in marks:
    if mark >= 40:
        passed+=1
    else:
        failed+=1

 
print("Passed:",passed)
print("Failed:",failed)

print("Passed percetage",passed/len(marks)*100)

print("Sorted marks:", sorted(marks))

print("Reverse marks:", sorted(marks, reverse=True))

m = int(input("Enter marks for search:"))

if m in marks:
    print("Student is in the list.")
else:
    print("Student is not in the list.")


#count students who scored exactly 100:
print("Student scored exactly 100:", marks.count(100))

#count highest and lowest marks:
sorted_marks = sorted(marks)
print("Second Highest Marks:", sorted_marks[-2])
print("Second Lowest Marks:", sorted_marks[1])

#check whether all students passed:

print("All students passed:", all(mark < 40 for mark in marks))

#grade distribution:

grade_A = 0
grade_B = 0
grade_C = 0
grade_D = 0
grade_E = 0
grade_F = 0

for mark in marks:
    if mark >= 90:
        grade_A += 1

    elif mark >= 80:
        grade_B += 1

    elif mark >= 70:
        grade_C += 1
    
    elif mark >= 60:
        grade_D += 1
    
    elif mark >= 40:
        grade_E += 1
    
    else:
        grade_F += 1

print("Grade A:", grade_A, "Students")
print("Grade B:", grade_B, "Students")
print("Grade C:", grade_C, "Students")
print("Grade D:", grade_D, "Students")
print("Grade E:", grade_E, "Students")
print("Grade F:", grade_F, "Students")