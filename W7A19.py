a=list(map(int,input().split()))
b=list(map(int,input().split()))
# 2 mảng tăng dần
A1=a+b
for i in range(len(A1)):
    for j in range(len(A1)-1):
        if A1[j]>A1[j+1]:
            A1[j],A1[j+1]=A1[j+1],A1[j]
print(A1)
# 2 mảng giam dần
A2=a+b
for i in range(len(A2)):
    for j in range(len(A2)-1):
        if A2[j]<A2[j+1]:
            A2[j],A2[j+1]=A2[j+1],A2[j]
print(A2)            
