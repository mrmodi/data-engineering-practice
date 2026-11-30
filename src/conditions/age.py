age = int(input("Give me user age "))

if age < 13 :
    print("User is child")
elif age >= 13 and age <= 19:
    print("User is Teenager")
elif age >=20 and age <= 59:
    print("User is Adult")
else:
    print("User is senior")       