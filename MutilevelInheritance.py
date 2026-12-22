'''
2. Multilevel Inheritance:
When a class inherits from another child class, forming a chain of inheritance, it is called Multilevel Inheritance.
Syntax:-
class A:
    pass

class B(A):
    pass

class C(B):
    pass
'''

class A:
    def getA(self,a):
        self.a=a
    def putA(self):
        print("A : ",self.a)

class B(A):
    def getB(self,b):
        self.b=b
    def putB(self):
        print("B : ",self.b)

class C(B):
    def getC(self,c):
        self.c=c
    def putC(self):
        print("C : ",self.c)


b1=C()
b1.getA(10)
b1.getB(20)
b1.getC(30)
b1.putA()
b1.putB()
b1.putC()

'''
Output:-
A :  10
B :  20
'''
