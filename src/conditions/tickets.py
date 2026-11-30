age = int(input("Give me user age "))
day = input("which day it is ")

price = 12 if age >= 18 else 8

if day == "wednesday":
    price -= 2

print("Ticket price for you is ",price)
