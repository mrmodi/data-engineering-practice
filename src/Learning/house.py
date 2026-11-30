name = input("What's your Name? ").capitalize()

match name:
 case "Harry" | "Harmione" | "Ron":
    print("Grryfindor")
 #case "Harmione":
  #  print("Grryfindor")
 #case "Ron":
  #  print("Grryfindor")
 case "Draco":
     print("slytherin")
 case _:
    print("who?")