'''
<p>Write 'kirana_bill.py' that asks for the customer name, item name, quantity and price per unit using input(), stores each answer in a variable, and prints them
back as one sentence with an f-string, such as: Priya bought 3 x Toor Dal at ₹142.50. Constraint: Do not do any arithmetic yet.</p>\
'''

customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
quantity = input("Enter quantity: ")
price_per_unit = input("Enter price per unit: ")

print(f"{customer_name} bought {quantity} x {item_name} at ₹{price_per_unit}.")

'''
Output:-
Enter customer name: Priya
Enter item name: Toor Dal
Enter quantity: 3
Enter price per unit: 142.50
Priya bought 3 x Toor Dal at ₹142.50.
'''

print("***************************************")

'''
<p>Extend 'kirana_bill.py' to convert the quantity with `int()` and the price with `float()` straight after input, then print each converted value with its `type()`,
and print the quantity turned back into text with `str()` joined to the word ' units' using +. Hint: `int('3.5')` fails, so enter whole numbers for quantity. Constraint:
Do not use try/except; enter only valid numbers.</p>
'''

customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
quantity = int(input("Enter quantity: "))
price_per_unit = float(input("Enter price per unit: "))

print(f"{customer_name} bought {quantity} x {item_name} at ₹{price_per_unit}.")

print(quantity, type(quantity))
print(price_per_unit, type(price_per_unit))

print(str(quantity) + " units") 

'''
Output:-
Enter customer name: Avni
Enter item name: Pasta
Enter quantity: 2
Enter price per unit: 100
Avni bought 2 x Pasta at ₹100.0.
2 <class 'int'>
100.0 <class 'float'>
2 units
'''

print("******************************************")

'''
<p>Add a bill row to 'kirana_bill.py' using f-string format specifiers: item name left-aligned in 15 characters, quantity right-aligned in 5, and price right-aligned
in 10 characters with 2 decimals. Print a header row above it with matching widths. Hint: `{item:<15}`, `{qty:>5}` and `{price:>10.2f}` are valid specifiers.</p>
'''

customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
quantity = int(input("Enter quantity: "))
price_per_unit = float(input("Enter price per unit: "))

print(f"{customer_name} bought {quantity} x {item_name} at ₹{price_per_unit}.")

print(quantity, type(quantity))
print(price_per_unit, type(price_per_unit))

print(str(quantity) + " units")

print(f"{'Item':<15}{'Qty':>5}{'Price':>10}")
print(f"{item_name:<15}{quantity:>5}{price_per_unit:>10.2f}")

'''
Output:-
Enter customer name: Avani
Enter item name: Pizza
Enter quantity: 7
Enter price per unit: 9879.323
Avani bought 7 x Pizza at ₹9879.323.
7 <class 'int'>
9879.323 <class 'float'>
7 units
Item             Qty     Price
Pizza              7   9879.32
'''

'''
<p>Finish 'kirana_bill.py' by printing a shop header that uses escape characters: the shop name inside double quotes, columns separated by `\t`, a blank line made
with `\n`, and a folder path such as C:\\kirana\\bills printed with `\\`. Then run it for ('Toor Dal', 2, 142.5), ('Sugar', 5, 44) and ('Chana Dal', 1, 99.999) and
paste the outputs as comments at the end.</p>
'''

print("\"Priya Kirana Store\"\tFolder: C:\\kirana\\bills\n")

name = input("Customer name: ")
item = input("Item name: ")
qty = int(input("Quantity: "))         
price = float(input("Price: "))        

print(f"{name} bought {qty} x {item} at ₹{price}.")

print(qty, type(qty))
print(price, type(price))

print(str(qty) + " units")

print(f"{'Item':<15}{'Qty':>5}{'Price':>10}")
print(f"{item:<15}{qty:>5}{price:>10.2f}")

'''
"Priya Kirana Store"	Folder: C:\kirana\bills

Customer name: Avani
Item name: Mexican
Quantity: 3
Price: 98.34
Avani bought 3 x Mexican at ₹98.34.
3 <class 'int'>
98.34 <class 'float'>
3 units
Item             Qty     Price
Mexican            3     98.34
'''

























