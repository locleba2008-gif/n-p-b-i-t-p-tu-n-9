a=list(map(int,input().split()))
A=[]
B=[]
for i in a:
    if i%2==0:
        A.append(i)
    else:
        B.append(i)
C=sorted(A) + (sorted(B))[::-1]       
print(C)     