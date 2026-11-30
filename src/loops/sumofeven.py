"""n = int(input("please enter the range : "))

sum_even = 0

for i in range(1,n+1):
    if i % 2 == 0:
        sum_even += i

print("sum of even number is: ",sum_even)"""

n = int(input("How many numbers do you want to enter : "))

numbers = []
sum_even = 0

for i in range(n):
    i = int(input(" enter a number : "))
    numbers.append(i)

    if i % 2 == 0:
        sum_even += i


print("Your list is : ",numbers)   
print("sum of even number is : ",sum_even)
