a=list(map(int,input().split()))
A=[]
for i in a:
    if i not in A:
        A.append(i)
B=[]
for i in A:
    if i==a.count(i):
        B.append(i)
if not B:
    print(0)
else:
    print(B)                    