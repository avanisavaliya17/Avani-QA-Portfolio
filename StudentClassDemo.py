class Student:

    def getData(self,fname,lname):
        self.f=fname
        self.l=lname
    def putData(self):
        print("First Name : ", self.f)
        print("Last Name : ", self.l)

s1=Student()

s1.getData("Avani", "Savaliya")
s1.putData()

'''
Output:-
First Name :  Avani
Last Name :  Savaliya
'''
