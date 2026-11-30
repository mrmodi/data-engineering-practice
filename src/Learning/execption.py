def main():
 x = get_int("what's x? ")
 print(f"x is {x}")

def get_int(prompt):
 while True:
  
  try:     
   return int(input(prompt))  
    # return int(input("what's x? "))
  except ValueError:
   #print("x is not int !!")
   pass
  #else:
   #return x

main()
  

  