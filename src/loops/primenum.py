n = int(input("write a number : "))
prime = True

if n > 1:
    for i in range(2,n):
        if (n % i) == 0:
            prime = False
            print("num is not a prime number !!")
            break


if prime:
 print("num is a Prime number !!")

                