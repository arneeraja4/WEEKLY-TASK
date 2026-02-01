#Exam Result Processing
n=int(input("Enter number of students: "))
dist=pas=fail=0
for i in range(n):
    marks=int(input("Enter marks: "))
    if marks>=75:
        result ="Distinction"
        dist+=1
    elif marks >= 50:
        result="Pass"
        pas+=1
    else:
        result="Fail"
        fail+=1
    print("Result:",result)
print("Distinction:",dist,"Pass:",pas,"Fail:",fail)
