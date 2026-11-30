def main():
    x = float(input("what's the temp? "))
    
    print(x,"in fernhit is = ",is_feh(x))

def is_feh(a):
 f = ((a * 9.0) / 5.0) + 32; 
 return f

main()
