s=input().split()
a=[]
for i in s:
    if len(a)==0 or i!=a[-1]:
        a.append(i)
b=''
for i in a:
    b=b+i+' '
print(b)            