#1. Using normal, *args and **kwargs together
def test(a,b,c,*d,**e):
    print("A:",a, "B:",b, "C:",c, "D:",d, "E:",e)

test(1,2,3,4,5,6,7,8,9,x=10,y=20,z=30)
#A: 1 B: 2 C: 3 D: (4, 5, 6, 7, 8, 9) E: {'x': 10, 'y': 20, 'z': 30}

#2. Arbitary Positional Argument (*args)
def test(*a):
    print("Values:", a)

test(10, 20, 30, 40, 50)
#Values: (10, 20, 30, 40, 50)

#3. Arbitrary Keyword Arguments (**kwargs)
def test(**a):
    print("Values:", a)

test(x=10, y=20, z=30)
#Values: {'x': 10, 'y': 20, 'z': 30}

#4. Addition:
def addition(*a):
    sum = 0
    for i in a:
        sum = sum + i

    print("Addition:", sum)

addition(10,20,30,40)
#Addition: 100

#5. (**Kwargs)
def student(**a):
    for i,j in a.items():
        print(i, ":", j)

student(name="Avani", age=25, city="Ahmedabad")
#name : Avani
#age : 25
#city : Ahmedabad
