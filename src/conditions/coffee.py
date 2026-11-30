size = input("which size do you want ")
extra_shot = input("Do you want extra shot ").capitalize()

if extra_shot == "Yes" :
    coffee = size + " coffee with extra shot"
else:
   coffee = size + " coffee"

  
print("Order : ",coffee) 

