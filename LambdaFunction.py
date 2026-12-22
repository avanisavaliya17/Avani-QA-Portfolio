#Lambda functions are short funtions that can have any number of arguments but only one expression. They are often used when a small, throwaway function is needed
#Lambda arguments: expression


def cube(x):
    return x*x*x
print("Cube of ",5," : ",cube(5))



cube1=lambda y:y*y*y
print("Cube of ",5," : ",cube1(5))



def oddeven(n):
    if n%2==0:
        print("Even")
    else:
        print("Odd")

oddeven(5)
#Odd


z=lambda a: "Even" if a%2==0 else "Odd"
print(z(5))
#Odd


#Addition
add = lambda a, b: a+b

print("Addition:", add(10, 20))
#Addition: 30

#Multiplication
mul = lambda a, b: a*b

print("Multiplication:", mul(5, 4))
#Multiplication: 20

#Maximum of Two Numbers
maxoftwo = lambda a, b: a if a > b else b

print(maxoftwo(10, 20))
#20

# 1. Find square of a number

square = lambda a: a*a
print(square(6)) #36


# 2. Find addition of three numbers

add = lambda a,b,c: a+b+c
print(add(10,20,30)) #60


# 3. Check whether a number is positive or negative

check = lambda n: "Positive" if n > 0 else "Negative"
print(check(-5)) #Negative
