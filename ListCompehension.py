#List Comprrehension

l=[i for i in range(1,10)] #[1, 2, 3, 4, 5, 6, 7, 8, 9]
print(l)

'''
l1=[]  #[1, 2, 3, 4, 5, 6, 7, 8, 9]
for i in range(1,10):
    l1.append(i)
print(l1)
'''

'''
l1=[i*i for i in range(1,10)]#[1, 4, 9, 16, 25, 36, 49, 64, 81]
print(l1)
'''


l2=["C","C++","Java","Python","C#","Android","NodeJs"]
l3=[len(i) for i in l2]
print(l3)


'''
l4=[12,23,34,45,56,67,78,89,90]
l5=[i for i in l4 if i%2==0]
print(l5)
'''

l6=[i.upper() for i in l2]
print(l6)
