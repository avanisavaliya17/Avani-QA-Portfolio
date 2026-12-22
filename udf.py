#1. Odd Even Function
def oddeven(a):
    if a%2==0:
        print(a," Is Even")
    else:
        print(a," Is Odd")

#2. Maximum of Two Numbers
def maxoftwo(a,b):
    if a>b:
        print(a," Is Max")
    else:
        print(b," Is Max")

#3. Maximum of Three Numbers
def maxofthree(a,b,c):
    if a>b:
        if a>c:
            print(a," Is Max")
        else:
            print(c," Is Max")
    elif b>c:
         print(b," Is Max")
    else:
         print(c," Is Max")

#4. Fibonacci Series
def fibonacci(n):
    a,b=0,1
    print(a,end=" ")
    while b<n:
        print(b,end=" ")
        a,b=b,a+b
    print()
