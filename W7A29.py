a=list(map(int,input().split()))
A=[]
for i in range(len(a)):
    j=i
    C=[a[j]]
    while j<=len(a)-2 and a[j]<=a[j+1]:
        C.append(a[j+1])
        j+=1
    A.append(C)
max_list=A[0]
for i in range(1,len(A)):
    if len(A[i])>len(A[0]):
        max_list=A[i]
print(max_list)                

    