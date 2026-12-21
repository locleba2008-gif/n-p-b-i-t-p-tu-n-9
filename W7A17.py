a=list(map(int,input().split()))
n=int(input())
A=[]
for i in a:
    if a.count(i)>(n/2) and i not in A:
        A.append(i)
if not  A:
    print('0')
else:
    print(A)    

