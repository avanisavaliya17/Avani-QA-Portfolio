#1. Calling Functon with Argument


def test(a=40, b=30, c=20, d=10):
    print("A :",a, "B :",b, "C :",c, "D :",d)
test(1,2,3,4)
#A : 1 B : 2 C : 3 D : 4

#2. Calling Function without Argument

def test(a=40, b=30, c=20, d=10):
    print("A :", a, "B :", b, "C :", c, "D :", d)

test()
#A : 40 B : 30 C : 20 D : 10

#3. Passing only some Argument

def test(a=40, b=30, c=20, d=10):
    print("A :", a, "B :", b, "C :", c, "D :", d)

test(100, 200)
#A : 100 B : 200 C : 20 D : 10

#4. Default Argument with Keyword Argument

def test(a=40, b=30, c=20, d=10):
    print("A :", a, "B :", b, "C :", c, "D :", d)

test(c=500, a=100)
#A : 100 B : 30 C : 500 D : 10

#5. Addition

def add(a, b):
    print(a + b)

add(10, 20) #30

#6. Default arguments must come after non-default arguments.

def test(a, b=20, c=30):
    print(a, b, c)

test(10)
#10 20 30f


