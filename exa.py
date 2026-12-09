print("Welcome to the Pattern Generator and Number Analyzer!")
print()

print("Select an option : ")

print("1. Right-Angled Triangle")
print("2. Pyramid")
print("3. Left-Angled Triangle")
print("4. Analyze a range of numbers")

print()

n=int(input("Enter a number from the above choices :"))

if n==1:
    for i in range(1,6):
        for j in range(i,0,-1):
            print("*",end=" ")
        print()

elif n==2:
    for i in range(1,6):
        for s in range(5-i):
            print(" ",end=" ")
        for j in range(2*i-1):
            print("*",end=" ")
        print()
   

elif n==3:
    for i in range(5,0,-1):
        for s in range(i-1):
            print(" ",end=" ")
        for j in range(i,6):
            print("*",end=" ")
        print()

elif n==4:
    num1=int(input("Enter the start of the range :"))
    num2=int(input("Enter the end of the range :"))


    summ=0

    for i in range(num1,num2+1):
        if i % 2 ==0:
            print(f"{i} is the even number.")
        else:
            print(f"{i} is the odd number.")
        
        summ = summ+i
 
    print(f"Sum of total numbers from {num1} to {num2} is : {summ}")