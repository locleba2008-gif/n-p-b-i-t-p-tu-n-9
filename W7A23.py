s=str(input()).split()
dem=0
for i in s:
    if len(s)>1 and i.isalpha() and i[0].isupper() and i[1:].islower():
        dem+=1
print(dem)         