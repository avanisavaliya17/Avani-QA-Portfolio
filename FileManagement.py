'''
file=open("tops1.txt","w")
file.write("Welcome to Python. \nAvani")
file.close()
print("File Written Successfully")
print("****************************")

file = open("tops1.txt", "r")
print(file.read())
file.close()
print("****************************")

file = open("tops1.txt", "a")
file.write("\nAppend")
file.close()
print("****************************")

file = open("tops1.txt", "r")
print(file.read())
file.close()
print("****************************")

file = open("tops2.txt", "w+")
file.write("This is w+ operation using python")
print("Current File Position : ",file.tell())
file.seek(0)
print("File Data : ",file.read())
file.close()
print("****************************")
'''
file = open("tops1.txt", "r+")
print("File Data : ", file.read())
print("Current File Position : ", file.tell())
file.seek(0)
file.write("Hello world")
file.seek(0)
print("Updated File Data : ", file.read())
file.close()

