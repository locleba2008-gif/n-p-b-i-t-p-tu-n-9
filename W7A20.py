def so_cs(n):
    k=0
    if n==0:
        return 0
    else:
        while n!=0:
            k+=1
            n=n//10
        return k    
N=list(map(int,input().split()))
k=int(input())
tong=0
for i in N:
    if so_cs(i)==k:
        tong+=i
print(tong)        