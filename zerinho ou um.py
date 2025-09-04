a,b,c=map(int,input().split(' '))
if a==b and a!=c:
    print("C")
elif a==c and a!=b:
    print("B")
elif a==b and a==c:
    print("*")
else:
    print("A")