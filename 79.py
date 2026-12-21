n=input('').lower()
A=set(n)
a=[]
for i in A:
    a.append(n.count(i))
gtln=max(a)
for x in A:
    if n.count(x)==gtln:
        print(x)
