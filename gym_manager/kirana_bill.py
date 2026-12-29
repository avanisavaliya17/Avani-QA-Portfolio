print("1***************************************")
'''
1. <p>Write 'kirana_bill.py' that asks for the customer name, item name, quantity and price per unit using input(), stores each answer in a variable, and prints them
back as one sentence with an f-string, such as: Priya bought 3 x Toor Dal at ₹142.50. Constraint: Do not do any arithmetic yet.</p>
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

print("2***************************************")

'''
2. <p>Extend 'kirana_bill.py' to convert the quantity with `int()` and the price with `float()` straight after input, then print each converted value with its `type()`,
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

print("3******************************************")

'''
3. <p>Add a bill row to 'kirana_bill.py' using f-string format specifiers: item name left-aligned in 15 characters, quantity right-aligned in 5, and price right-aligned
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

print("4******************************************")

'''
4. <p>Finish 'kirana_bill.py' by printing a shop header that uses escape characters: the shop name inside double quotes, columns separated by `\t`, a blank line made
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
Output:-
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

print("5****************************************")

'''
5. <p>Replace the fixed rate in 'kirana_bill.py' by asking for a category code: G for grocery (5% GST), S for snacks (12%) and H for household (18%). Choose the rate
with if/elif/else, and for any other code print 'Invalid category' and no bill. Hint: Compare text with `==`, not `=`. Constraint: Enter codes in capital letters.</p>
'''

print("\"Priya Kirana Store\"\tFolder: C:\\kirana\\bills\n")

customer_name = input("Customer name: ")
item_name = input("Item name: ")
category = input("Category code (G/S/H): ")
quantity = int(input("Quantity: "))
price_per_unit = float(input("Price per unit: "))

if category == "G":
    gst_rate = 0.05
elif category == "S":
    gst_rate = 0.12
elif category == "H":
    gst_rate = 0.18
else:
    print("Invalid category")
    raise SystemExit

amount = quantity * price_per_unit
gst_amount = amount * gst_rate
total_amount = amount + gst_amount

print(f"\n{customer_name} bought {quantity} x {item_name} at ₹{price_per_unit}.")
print(f"Amount: {amount:.2f} | GST ({int(gst_rate * 100)}%): {gst_amount:.2f} | Total: {total_amount:.2f}\n")

print(f"{'Item':<15}{'Qty':>5}{'Price':>10}")
print(f"{item_name:<15}{quantity:>5}{price_per_unit:>10.2f}")

'''
Output:-
"Priya Kirana Store"	Folder: C:\kirana\bills

Customer name: Avani
Item name: Kathyavadi
Category code (G/S/H): S
Quantity: 4
Price per unit: 400

Avani bought 4 x Kathyavadi at ₹400.0.
Amount: 1600.00 | GST (12%): 192.00 | Total: 1792.00

Item             Qty     Price
Kathyavadi         4    400.00
'''

print("6****************************************")

'''
6. <p>Add discount rules to 'kirana_bill.py' using comparison and logical operators: 5% off the amount when it is at least ₹1,000 and the customer is a member (Y/N),
plus ₹10 off when the quantity is an exact multiple of 12. Print the discount line only when a discount applies. Hint: `quantity % 12 == 0` is True for 12, 24 and
36.</p>
'''

name = input("Customer name: ")
item = input("Item name: ")
cat = input("Category (G/S/H): ")
qty = int(input("Quantity: "))
price = float(input("Price: "))
member = input("Member (Y/N): ")

if cat == "G":
    gst_rate = 5
elif cat == "S":
    gst_rate = 12
elif cat == "H":
    gst_rate = 18
else:
    print("Invalid category")
    exit()

amount = qty * price
gst = amount * gst_rate / 100

discount = 0
if amount >= 1000 and member == "Y":
    discount = discount + (amount * 0.05)

if qty % 12 == 0:
    discount = discount + 10

total = amount + gst - discount

print()
print(f"Customer: {name}")
print(f"Item: {item} ({qty} x {price})")
print(f"Amount: {amount:.2f}")
print(f"GST ({gst_rate}%): {gst:.2f}")

if discount > 0:
    print(f"Discount: -{discount:.2f}")

print(f"Total: {total:.2f}")

'''
Output:-
Customer name: Avani
Item name: Tuver
Category (G/S/H): S
Quantity: 2
Member (Y/N): Y

Customer: Avani
Item: Tuver (2 x 200.0)
Amount: 400.00
GST (12%): 48.00
Total: 448.00
----------------
Customer name: Avani
Item name: Tuver
Category (G/S/H): G
Quantity: 2
Price: 20
Member (Y/N): N

Customer: Avani
Item: Tuver (2 x 20.0)
Amount: 40.00
GST (5%): 2.00
Total: 42.00
'''

print("7****************************************")

'''
6. <p>Finish 'kirana_bill.py' with a nested if for delivery: ask whether home delivery is wanted (Y/N); add ₹20 only when the final bill is below ₹500, otherwise
print 'Free delivery'. Test with (G, 12 units at ₹100, member Y, delivery Y), (S, 3 at ₹40, N, Y), (H, 1 at ₹250, N, N) and category X, and paste all four outputs
as comments.</p>
'''

name = input("Customer name: ")
item = input("Item name: ")
cat = input("Category (G/S/H): ")
qty = int(input("Quantity: "))
price = float(input("Price: "))
member = input("Member (Y/N): ")
delivery = input("Home delivery (Y/N): ")

if cat == "G":
    gst_rate = 5
elif cat == "S":
    gst_rate = 12
elif cat == "H":
    gst_rate = 18
else:
    print("Invalid category")
    exit()

amount = qty * price
gst = amount * gst_rate / 100

discount = 0
if amount >= 1000 and member == "Y":
    discount = discount + (amount * 0.05)

if qty % 12 == 0:
    discount = discount + 10

final_bill = amount + gst - discount

delivery_msg = "No delivery"
if delivery == "Y":
    if final_bill < 500:
        final_bill = final_bill + 20
        delivery_msg = "Delivery fee: 20.00"
    else:
        delivery_msg = "Free delivery"

print()
print(f"Customer: {name}")
print(f"Item: {item} ({qty} x {price})")
print(f"Amount: {amount:.2f}")
print(f"GST ({gst_rate}%): {gst:.2f}")

if discount > 0:
    print(f"Discount: -{discount:.2f}")

print(delivery_msg)
print(f"Final Bill: {final_bill:.2f}")

'''
Output:-
Customer name: Brinda
Item name: Punjabi
Category (G/S/H): S
Quantity: 23
Price: 45
Member (Y/N): Y
Home delivery (Y/N): Y

Customer: Brinda
Item: Punjabi (23 x 45.0)
Amount: 1035.00
GST (12%): 124.20
Discount: -51.75
Free delivery
Final Bill: 1107.45
'''

print("8***********************************************")

'''
8. <p>Extend 'kirana_bill.py' to calculate the line amount as quantity times price and the GST amount as 5% of it using `*` and `/`, then print amount, GST and total
rounded to 2 decimals. Hint: `round(value, 2)` rounds to 2 places. Constraint: Use the fixed 5% rate for now. If you missed the last session, build a small version
that reads item, quantity and price first.</p>
'''

item = input("Item name: ")
qty = int(input("Quantity: "))
price = float(input("Price: "))


amount = qty * price
gst = (amount * 5) / 100
total = amount + gst

print()
print(f"Item: {item}")
print(f"Amount: {round(amount, 2)}")
print(f"GST (5%): {round(gst, 2)}")
print(f"Total: {round(total, 2)}")

'''
Output:-
Item name: MAXICAN
Quantity: 4
Price: 1000

Item: MAXICAN
Amount: 4000.0
GST (5%): 200.0
Total: 4200.0
'''


