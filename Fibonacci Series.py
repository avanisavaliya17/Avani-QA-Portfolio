
#0 1 1     2 3 5 8 13 21 34 55 89 - Fibonacci Series
#a b a+b
#  a b    a+b  

'''
n=int(input("Enter range for Fibonacci Series: "))

a,b=0,1
print(a, end=" ")  #Static che so print karay dedhu
while b<n:
    print(b,end=" ")
    a,b=b,a+b
'''

'''
#Print first 5 Fibonacci Numbers
a=0
b=1
count=0
while count<5:
    print(a)
    c=a+b
    a=b
    b=c
    count=count+1
'''

#Print first 15 Fibonacci Numbers
a=0
b=1
count=0
while count<15:
    print(a)
    c=a+b
    a=b
    b=c
    count=count+1

