#items = ["apple", "banana", "orange", "apple", "mango"]

n = int(input("How many items do you want to add? "))

items = []

for i in range(n):
    item = input("Item name: ")
    items.append(item)
    
print("Item List is:", items)    

unique_item = set()

for item in items:
    if item in unique_item:
        print(" duplicate : ",item)
        break
    else:
        unique_item.add(item)

print("Unique Item = ",unique_item)    