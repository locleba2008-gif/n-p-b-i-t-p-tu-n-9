s=input('').lower()
S=dict.fromkeys(s)
for x in S:
    print(x,s.count(x),sep=':',end=' ')