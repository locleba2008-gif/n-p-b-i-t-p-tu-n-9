N,T=map(int,input().split())
# năm 2020
a=[31,29,31,30,31,30,31,31,30,31,30,31]
s=0
if T<1 or T>12:
    print('None')
else:
    if N<0 or N>a[T-1]:
        print('None')
    else:
        for i in range(T-1):
            s+=a[i]
        s+=N
        print(s)            