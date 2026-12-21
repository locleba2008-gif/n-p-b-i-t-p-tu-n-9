s=input().lower()
x=input()
if x not in s:
    print('-1')
else:
    s=s[::-1]
    count=s.index(x)
    print(len(s)-1-count)    