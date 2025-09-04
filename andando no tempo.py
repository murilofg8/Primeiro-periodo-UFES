a,b,c=map(int,input().split())
anos=[a,b,c]
anos.sort()
if anos[2]-anos[1]==anos[0] or a==b or a==c or b==c:
    print("S")
else:
    print("N")