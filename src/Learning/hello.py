"""name = input("What's your name ? ")
#remove whitespace from string and capitalize() first letter in upper case
name = name.strip().title()
print("hello", name)

for i in range(n):
 i=i+1
print(i + 1, end="")

n = int(input())

arr = list(map(int, input().split()))

print(n)
print(arr)"""

if __name__ == '__main__':
    N = int(input())
    
    my_list = []
    
    for _ in range(N):
     command = input().split()
     
     if command[0] == "insert":
        my_list.insert(int(command[1]),int(command[2]))
        
     elif command[0] == "print":
            print(my_list)
           
     elif command[0] == "remove":
            my_list.remove(int(command[1]))
        
     elif command[0] == "append":
            my_list.append(int(command[1]))
            
     elif command[0] == "sort":
            my_list.sort()
        
     elif command[0] == "pop":
            my_list.pop()
            
     elif command == "reverse":
            my_list.reverse()       
     
