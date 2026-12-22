p = [1, 2, 1.1, 2.2, "Tops", True, 10, 20, "Python", False, 1, 2]

print(p)

'''
p.append(100)
print(p)
'''

'''
p1=p.copy()
print(p1)
'''

'''
p.clear()
print(p)
'''

'''
print(p.count(1))
'''

'''
p2 = [1000,2000]
p.extend(p2)
print(p)
'''

'''
print(p.index(10))
'''

'''
p.insert(5,101)
print(p)
'''

'''
p.pop()
print(p)
'''

'''
p.pop(4)
print(p)
'''

'''
p.remove(20)
print(p)
'''

'''
p.reverse()
print(p)
'''
'''
p=[]

for i in range(1000, 1101):
    if i%5==0 and i%7!=0:
        p.append(i)
print(p)
'''

#List to Set
l=[1,2,3,10,20,"tops",True,"Python",False,10,20,1,2]
s2=set(l)
print(s2)
