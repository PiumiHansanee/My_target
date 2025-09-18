
#You are going out to lunch with your friends. The restaurant adds a 10% tax to the bill, and you all want to leave a 15% tip on the original total (before tax).

#Write a program that does the following:

#Asks the user for the total cost of the meal before any tax or tip.

#Calculates the amount of tax (10%).

#Calculates the amount of tip (15%).

#Calculates the final total cost (meal + tax + tip).

#Prints out a breakdown showing the tip, tax, and final total.


total = 0
No_of_items = input("Enter the number of items: ")

for No_of_items in range(int(No_of_items)):
    item = input("Enter the item: ")
    unit_price = float(input("Enter the unit price: "))
    quantity = int(input("Enter the quantity: "))
    price = float(unit_price * quantity)
    total += price
    

print(f"The total price is: {total}")
tip = float(total * 0.15)
print(f"The tip is: {tip}")
tax = float(total * 0.10)
print(f"The tax is: {tax}")
final_total = float(total + tip + tax)
print(f"The final total is: {final_total}")