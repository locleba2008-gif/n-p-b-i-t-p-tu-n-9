
a=input()

k=int(input())
A=[]
if k>=len(a):
    print(int(a))
else:    
    for i in range(len(a)-k+1):
        a1=a[i:i+k]
        A.append(int(a1))
    print(max(A))    
 



