'''<p>Create 'member_profile.py' in your 'gym_manager' folder with six variables for one fictional member: `member_name` (str), `age` (int, 16 to 60), `monthly_fee`
(float, such as 1499.50), `plan` (str), `is_active` (bool) and `locker_number` set to None. Print each variable's name, value and `type()` on one line. Hint: print()
accepts several values separated by commas. Constraint: Do not use input() or arithmetic yet.</p>'''

member_name = "Avani"
age = 29
monthly_fee = 1499.50
plan = "Premium"
is_active = True
locker_number = None

print("Member Name:", member_name, type(member_name))
print("Age:", age, type(age))
print("Monthly Fee:", monthly_fee, type(monthly_fee))
print("Plan:", plan, type(plan))
print("Is Active:", is_active, type(is_active))
print("Locker Number:", locker_number, type(locker_number))

print("**************************************************************")

'''<p>Extend 'member_profile.py' with a constant `JOINING_FEE` set to 500 and written in capitals, trainer details assigned on one line with multiple assignment
(`trainer_name, trainer_shift = ...`), and two visit counters `visits_week1` and `visits_week2` set to 0 with chained assignment. Print all of them with labels.
Constraint: Use snake_case for every variable except the constant.</p>'''

member_name = "Janvi"
age = 29
monthly_fee = 1499.50
plan = "Premium"
is_active = True
locker_number = None

JOINING_FEE = 500


trainer_name, trainer_shift = "Hitesh", "Morning"

visits_week1 = visits_week2 = 0


print("Member Name:", member_name)
print("Age:", age)
print("Monthly Fee:", monthly_fee)
print("Plan:", plan)
print("Is Active:", is_active)
print("Locker Number:", locker_number)

print("Joining Fee:", JOINING_FEE)
print("Trainer Name:", trainer_name)
print("Trainer Shift:", trainer_shift)
print("Visits Week 1:", visits_week1)
print("Visits Week 2:", visits_week2)

print("*************************************************")

'''<p>Finish 'member_profile.py' by showing dynamic typing: set `locker_number` to the int 14, then to the string 'L-14', printing its `type()` after each change.
Then run the program for two different fictional members by editing the values, and paste both outputs as comments at the end of the file. Hint: A variable can be
re-assigned to a value of another type at any time.</p>'''

member_name = "Brinda"
age = 25
monthly_fee = 1499.50
plan = "Premium"
is_active = True
locker_number = None

JOINING_FEE = 500

trainer_name, trainer_shift = "Rahul", "Morning"

visits_week1 = visits_week2 = 0

locker_number = 14
print(type(locker_number))

locker_number = "L-14"
print(type(locker_number))

print("Member Name:", member_name)
print("Age:", age)
print("Monthly Fee:", monthly_fee)
print("Plan:", plan)
print("Is Active:", is_active)
print("Joining Fee:", JOINING_FEE)
print("Trainer Name:", trainer_name)
print("Trainer Shift:", trainer_shift)
print("Visits Week 1:", visits_week1)
print("Visits Week 2:", visits_week2)

'''Output:-
Member Name: Avani <class 'str'>
Age: 29 <class 'int'>
Monthly Fee: 1499.5 <class 'float'>
Plan: Premium <class 'str'>
Is Active: True <class 'bool'>
Locker Number: None <class 'NoneType'>
**************************************************************
Member Name: Janvi
Age: 29
Monthly Fee: 1499.5
Plan: Premium
Is Active: True
Locker Number: None
Joining Fee: 500
Trainer Name: Hitesh
Trainer Shift: Morning
Visits Week 1: 0
Visits Week 2: 0
*************************************************
<class 'int'>
<class 'str'>
Member Name: Brinda
Age: 25
Monthly Fee: 1499.5
Plan: Premium
Is Active: True
Joining Fee: 500
Trainer Name: Rahul
Trainer Shift: Morning
Visits Week 1: 0
Visits Week 2: 0
'''



