#Compulsory pass Key value
#Last value remove by d.popitem 


d={123:"Avani",909:"Jaymin",878:"Ajay",545:"Kamal"}

'''
print(d) #{123: 'Avani', 909: 'Jaymin', 878: 'Ajay', 545: 'Kamal'}

print(d[909]) #Jaymin

print(d.get(123)) #Avani

print(d.items()) #dict_items([(123, 'Avani'), (909, 'Jaymin'), (878, 'Ajay'), (545, 'Kamal')])

print(d.keys()) #dict_keys([123, 909, 878, 545])

print(d.values()) #dict_values(['Avani', 'Jaymin', 'Ajay', 'Kamal'])

d.pop(878) #{123: 'Avani', 909: 'Jaymin', 545: 'Kamal'}
print(d)


d.popitem() #{123: 'Avani', 909: 'Jaymin', 878: 'Ajay'}
print(d)

d1={11:"Ajay",22:"Kamal",33:"Vimal",89:"Kirtan"}
d.update(d1)
print(d) #{123: 'Avani', 909: 'Jaymin', 878: 'Ajay', 545: 'Kamal', 11: 'Ajay', 22: 'Kamal', 33: 'Vimal', 89: 'Kirtan'}


#One by one access (ITERATE) use FOR LOOP
for i in d:
    print(i," : ",d[i])
#123  :  Avani
#909  :  Jaymin
#878  :  Ajay
#545  :  Kamal


print("--------------")

d={}
n=int(input("Enter Number : "))

for i in range(1,n+1):
    d[i]=i*i

print(d)

print("---------------------")
'''
