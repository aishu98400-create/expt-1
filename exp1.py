#student mark,percentage and grade
name= input("enter student name:")
n= int(input("enter number of subjects:"))
    total=0
    for i in range(1,n+1)
        mark=float(input(f" enter mark for subject {i}:"))
        total+= mark
    percentage= total/n
    if percentage>=100:
       Grade="A++"
       performance="Fabulous"
    elif percentage>=90:
        Grade="A+"
        performance="outstanding"
    elif percentage>=80:
        Grade="A"
        performance="excellent"
    elif percentage>=70:
        Grade="B"
        performance="very good"
    elif percentage>=60:
        Grade="c"
        performance="good"
    elif percentage>=50:
        Grade="D"
        performance="average"
    else:
         Grade="F"
         performance="need improvement"
    print("/n--- Academic performance---")
    print("student name:",name)
    print("total marks:",total)
    print("Grade:",round(percentage,2),"%")
    print("Grade:",Grade)
    print("performance:", performance)
