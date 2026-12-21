N = int(input())
n = list(map(int, input().split()))
A=[]
for i in range(len(n)):
    if n[i]<=N:
        C=[]
        j=i
        while j<=len(n)-1 and n[j]<=N:
            C.append(n[j])
            j+=1
    A.append(C)  
if A:          
    max_list=A[0]
    for i in range(1,len(A)):
        if len(A[i])>len(max_list):
            max_list=A[i]
    print(max_list)  
else:
    print([])          



                

