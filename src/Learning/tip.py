def main():
 
 bill_amount = float(input("what's the bill amount = "))
 tip_percentage = float(input("what's the tip percentage = "))

 tip,total = calculate_bill(bill_amount,tip_percentage)

 print("Tip amount is ",f"{tip:.2f}")
 print("Total amount is ",f"{total:.2f}")


def calculate_bill(bill_amount,tip_percentage):
    
    tip_amount = bill_amount * (tip_percentage / 100)
    total_amount = bill_amount + tip_amount
    
    return tip_amount,total_amount

main()    




