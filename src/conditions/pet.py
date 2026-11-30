pet = input("what's your pat ").capitalize()
age = int(input("what's the age of your pet "))

if pet == "Dog":
    if age < 2:
        print("Puppy food")
    else:
        print("Dog food")

elif pet == "Cat":
    if age > 5:
        print("Senior cat food")
    else:
        print("kitten food")

else:
    print("I don't have info")