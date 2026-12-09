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