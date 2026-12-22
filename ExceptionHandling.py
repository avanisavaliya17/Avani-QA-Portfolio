'''
#Exception: It is an abnormal situation that arises during the run time ofa program. if we do not handle the exception then our program will be terminated.
'''

print("Start Code")
try:
    a=int(input("Enter A : "))
    b=int(input("Enter B : "))
    c=a/b
    print("Division : ",c)
    l=[10,34,55,66,77,88]
    index=int(input("Enter Index Number : "))
    print("Data : ", l[index])
except ZeroDivisionError as e:
    print("Exception Caught", e)
except ValueError as e:
    print("Exception Caught", e)
except IndexError as e:
    print("Exception Caught", e)
print("End Code")

'''
OUTPIT:1
Start Code
Enter A : 10
Enter B : 0
Exception Caught division by zero
End Code

OUTPUT:2
Start Code
Enter A : 0
Enter B : 56
Division :  0.0
Enter Index Number : 3
Data :  66
End Code

OUTPUT:3
Start Code
Enter A : 56
Enter B : 45
Division :  1.2444444444444445
Enter Index Number : 6
Exception Caught list index out of range
End Code

'''

'''
print("Start Code")

a = int(input("Enter A: "))
b = int(input("Enter B: "))

c = a / b

print("Division:", c)

print("End Code")
'''

'''
try:
    a = 10
    b = 0
    print(a / b)

except ZeroDivisionError as e:
    print("Exception Caught:", e)
'''
'''
print("Start Code")

try:
    a = int(input("Enter A: "))
    b = int(input("Enter B: "))

    c = a / b

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter numbers only")

else:
    print("Division:", c)

finally:
    print("Program Completed")

print("End Code")
'''

'''
#1. ZeroDivisionError:- Occurs when we divide a number by zero.

try:
    a = 10
    b = 0
    print(a / b)

except ZeroDivisionError as e:
    print("Exception Caught:",e)
#Exception Caught: division by zero
'''
'''
#2. ValueError:- Occurs when we provide an invalid value for a conversion or operation.

try:
    a = int(input("Enter Number: "))
    print(a)

except ValueError as e:
    print("Exception Caught:", e)
#Enter Number: 5656
#5656
'''
'''
#3. IndexError:- Occurs when we try to access an index that does not exist in a list.

try:
    l = [10, 20, 30, 40]
    print(l[10])

except IndexError as e:
    print("Exception Caught:", e)
'''
'''
#4. Using try, except, else and finally

print("Start Code")

try:
    a = int(input("Enter A: "))
    b = int(input("Enter B: "))

    c = a / b

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter numbers only")

else:
    print("Division:", c)

finally:
    print("Program Completed")

print("End Code")

OUTPUT: 1
Start Code
Enter A: 10
Enter B: 2
Division: 5.0
Program Completed
End Code

OUTPUT: 2
Start Code
Enter A: 10
Enter B: 0
Cannot divide by zero
Program Completed
End Code
'''
