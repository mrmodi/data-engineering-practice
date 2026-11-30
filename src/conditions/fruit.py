fruit = input("please write the fruit ").capitalize()


if fruit == "Banana":
    
    color = input("what's the color ").capitalize()

    if color == "Green":
        print("your ",fruit," is unripe")
    elif color == "Yellow":
         print("your ",fruit," is ripe")   
    else:
        print("your ",fruit," is Overripe")    

else:
    print("I don't have info")        