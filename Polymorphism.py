'''
Polymorphism: - Poly means Many and Morphism means Forms.

Polymorphism means one thing having many forms.

Types of Polymorphism:-
1. 1. Method Overriding
2. Method Overloading (Python does not support traditional method overloading directly).
3. Operator Overloading
'''

class A:
    def show(self):
        print("This is Class A")

class B:
    def show(self):
        print("This is Class B")

obj1 = A()
obj2 = B()

obj1.show()
obj2.show()

'''
Output:-
This is Class A
This is Class B
'''

'''
1. Method Overriding:- When a child class has a method with the same name as its parent class, it is called Method Overriding
'''

class A:
    def show(self):
        print("Parent class")

class B(A):
    def show(self):
        print("Child class")

obj = B()
obj.show()

'''
Output:-
Child class
'''

'''
2. Method Overloading:- When multiple methods have the same name but different parameters, it is called Method Overloading in languages that support it.
'''
class Demo:
    def add(self, a, b=0, c=0):
        print("Addition:", a+b+c)

obj = Demo()

obj.add(10)
obj.add(10, 20)
obj.add(10, 20, 30)

'''
Output:-
Addition: 10
Addition: 30
Addition: 60
'''

'''
3. Operator Overloading:- When the same operator performs different operations depending on the values, it is called Operator Overloading.
'''

a = 10
b = 20

print(a + b)

x = "Hello "
y = "Python"

print(x + y)

'''
Output:-
30
Hello Python

'''

