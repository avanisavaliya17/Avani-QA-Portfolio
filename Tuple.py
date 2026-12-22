t = (1, 2, 1.1, 2.2, "Tops", [100, 200, 300], True, "Python", False, 10,20, 1, 2)

print(t) #(1, 2, 1.1, 2.2, "Tops", [100, 200, 300], True, "Python", False, 10,20, 1, 2)
print(t.index(10)) #9
print(t.count(1)) #3

for i in t:
    print(i)
#1
#2
#2.2
#Tops
#[100, 200, 300]
#True
#Python
#False
#10
#20
#1
#2
 
print(20 in t) #True
    
print(t[5]) #[100, 200, 300]

t[5].append(400)
print(t) #(1, 2, 1.1, 2.2, 'Tops', [100, 200, 300, 400], True, 'Python', False, 10, 20, 1, 2)

