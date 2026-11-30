marks = int(input("what's score of student "))

if marks >= 101:
    print("PLease verify the marks")
    exit()

if marks >=90 : 
    print("your garde is A")
elif marks >= 80: 
    print("your grade is B")
elif marks >= 70:
    print("your grade is C")
elif marks >= 60: 
    print("your grade is D")
else:
    print("your grade is F")                