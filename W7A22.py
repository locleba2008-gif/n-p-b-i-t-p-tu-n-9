N=list(map(str,input().split()))
A=[]
for i in N:
    A.append(N.count(i))
B=[]
C=[]
for i in A:
    if A[i]==max(A):
        B.append(N[i])
        C.append(len(N[i]))
for i in B:
    if len(i)==min(C):
        print(i)
        break      