#1. Local Variable

def myfun():
    name="Python Language"
    print(name)
name="Python"
myfun()
#Python Language

#2. Global Variable

def myfun():
    print(name)
name="Python"
myfun()
#Python

#3. With Global Keyword

def myfun():
    global name
    print("1st ",name)
    name="Python Language"
    print("2nd ",name)

name="Python"
myfun()
print("3rd ",name)

#1st  Python
#2nd  Python Language
#3rd  Python Language

print("------------------------")

x = 100

def myfun():
    x = 200
    print("Inside:", x)

myfun()

print("Outside:", x)

#Inside: 200
#Outside: 100

