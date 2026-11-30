def main():
    num = get_num()
    meow(num)

def get_num():
 while True:
    n = int(input("How many times "))
    if n > 0:
     return n
   

def meow(x):
 for i in range(x):
  print("Meow")

main()