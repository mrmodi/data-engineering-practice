numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]

positive_num_count = 0
positive_num_list =[]

for num in numbers:
    if num > 0:
        positive_num_count += 1
        positive_num_list.append(num)

print("postive numbers count is: ", positive_num_count)        
print("positive number list: ",positive_num_list)   
