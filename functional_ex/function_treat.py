marks=[78,52,45,63,78,46,67,54,68,52,32,45,64,78,32,72,98,35,14,10]

print("total student",len(marks))

print("highest marks",max(marks))

print("lowest marks",min(marks))

print("average marks",sum(marks)/20)




passed=0
failed=0
total=0


for mark in marks:
    if mark>= 40:
        passed+=1

    else:
        failed+=1

    if mark==100:
        total+=1

print("passed :- ",passed)

print("failed :- ",failed)


print("sorted marks :- ",sorted(marks))

print("sorted reverse :- ",sorted(marks,reverse=True))

n= int(input("enter marks for search : "))

print("passed percentage",passed/len(marks)*100)

if n in marks:
    print("student is in the list :")

else:
    print("student is not in the list :")    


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
