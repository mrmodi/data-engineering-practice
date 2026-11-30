n = int(input("which number table you want : "))

for i in range(1,11):
    if i == 5:
        continue
    print(n," x ",i ," = ", n * i)

