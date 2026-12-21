s=input()
s=s.split()
s=''.join(s)
count=0
for x in s:
    if x==x.lower():
        count+=1
print(count)        
