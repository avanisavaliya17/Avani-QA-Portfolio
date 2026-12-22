'''
Creating a new class from an existing class is called an Inheritance.

Types of Inheritance:
1. Single Inheritance
2. Multilevel Inheritance
3. Multiple Inheritance
4. Hierarchical Inheritance
5. Hybird Inheritance

Syntax:-
class Parent:
    # Parent class properties and methods
    pass

class Child(Parent):
    # Child class properties and methods
    pass
'''

#Example:-
class Father:
    def show(self):
        print("This is Father class")

class Son(Father):
    def display(self):
        print("This is Son class")

obj = Son()

obj.show()
obj.display()

'''
Output:-
This is Father class
This is Son class
'''
