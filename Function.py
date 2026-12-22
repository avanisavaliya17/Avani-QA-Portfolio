'''
Function: It is a set of instruction that perform a specific task.

1. User Defined : Created by user
2. Library(in built) : print, append, extend, copy, clear, etc

'''
'''
#Function with No Argument & No Return Value.

def printLine():
    print("*"*50)
printLine() #**************************************************
print("Welcome to User defined function using Python.") #Welcome to User defined function using Python.
#printLine() #**************************************************

#Function with Argument But No Return Value.

def add(a,b):
    print("Addition : ", a+b)

x=int(input("Enter Value : "))
y=int(input("Enter Value : "))
add(x,y)
'''
#Function with Argument & Return Value

def sub(a,b):
    return a-b

x=int(input("Enter Value : "))
y=int(input("Enter Value : "))
print("Subtraction : ", sub(x,y))

