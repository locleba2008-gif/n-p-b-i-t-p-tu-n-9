a=input()
tong=0
dem=0
for i in a.split():
    if i.isnumeric():
        tong+=int(i)
        dem+=1
if dem==0:
    print(0)
else:
    print(tong/dem)            