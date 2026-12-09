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

