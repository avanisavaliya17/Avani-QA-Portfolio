import random

print(random.randint(1000,9999))
print(random.choice([1,2,10,20,"Tops",True,"Python"]))

l=[]
lucky=[]

for i in range(1,101):
    i.append(i)

for i in range(10):
    num=random.choice(l)
    lucky.append(num)
    l.remove(num)

print(l)
print(lucky)
