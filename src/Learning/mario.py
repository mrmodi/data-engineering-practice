"""print("#")
print("#")
print("#")

for _ in range(3):
 print("#")"""

def main():
    x = int(input("how many column "))
    y  = int(input("how many Row "))
    print_column(x)
    print_row(y)

def print_column(height):
    for _ in range(height):
     print("#" * height)

def print_row(width):
      print("?" * width)

main()     