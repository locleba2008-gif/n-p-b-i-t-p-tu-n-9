s=input()
count=0
for x in s:
    if x!=x.lower():
        count+=1
print(count)        