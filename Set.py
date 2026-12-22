s={1,2,1.1,2.2,"tops",True,"Python",False,10,20,1,2}
s1={100,200,300}
'''
print(s) #{False, 1.1, 2.2, 1, 2, 'Python', 10, 20, 'tops'}

s.add(100)
print(s) #{False, 1.1, 2.2, 1, 2, 100, 10, 'tops', 20, 'Python'}

print(s.difference(s1)) #{False, 1.1, 2.2, 2, 1, 'tops', 10, 20, 'Python'}
print(s1.difference(s)) #{200, 100, 300}

s.discard(10)
print(s) #{False, 1.1, 'Python', 2.2, 1, 2, 'tops', 20}

print(s.intersection(s1)) #{100}

s.pop() #{1.1, 2.2, 1, 2, 10, 'Python', 20, 'tops'}
print(s)

s.remove(1)
print(s) #{False, 1.1, 2.2, 2, 10, 'Python', 'tops', 20}


print(s.union(s1)) #{False, 1.1, 2.2, 1, 2, 100, 200, 10, 300, 'tops', 20, 'Python'}

for i in s:
    print(i)
#False
#1.1
#2.2
#1
#2
#tops
#10
#20


l=[1,2,3,10,20,"tops", True,"Python", False,10,20,1,2]
s2=set(l)
print(s2) #{False, 1, 2, 3, 10, 'Python', 'tops', 20}

print("****************************************")

s.pop() #{1.1, 2.2, 1, 2, 10, 'Python', 20, 'tops'}
print(s)

s.update([1999,2999])
print(s)
'''
-
