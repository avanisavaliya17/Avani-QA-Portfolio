#Compulsory pass Key value
#Last value remove with 


d={123:"Avani",909:"Jaymin",878:"Ajay",545:"Kamal"}

print(d)
print(d[909])
print(d.get(123))
print(d.items())
print(d.keys())
print(d.values())

d.pop(878)
print(d)

d.popitem()
print(d)

d1={11:"Ajay",22:"Kamal",33:"Vimal",89:"Kirtan"}
d.update(d1)
print(d)


#One by one access (ITERATE) use FOR LOOP
for i in d:
    print(i," : ",d[i])


print("--------------")

d={}
n=int(input("Enter Number : "))

for i in range(1,n+1):
    d[i]=i*i

print(d)

print("---------------------")

