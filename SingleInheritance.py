'''
1. Single Inheritance:
When one child class inherits from one parent class, it is called Single Inheritance.

Syntax:-
class A:
    pass

class B(A):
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

b1=B()
b1.getA(10)
b1.getB(20)
b1.putA()
b1.putB()

'''
Output:-
A :  10
B :  20
'''
