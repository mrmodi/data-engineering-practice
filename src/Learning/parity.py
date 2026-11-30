def main():

 x = int(input(" what's x? "))

 if is_even(x):
  print("num is even")
 else:
  print("num is odd")
  
def is_even(a):
    #return True if a % 2 == 0 else False
    return a % 2 == 0

main()




