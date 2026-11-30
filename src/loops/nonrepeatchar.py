input_str = input("write something : ")

for char in input_str:
   
   if input_str.count(char) == 1:
      print("char is : ", char )
      # if asked for first char only
      break
