n1=int(input())
n2=int(input())
n3=int(input())
if n1<n2 and n2<n3:
    print(1)
    print(2)
    print(3)
elif n1<n2 and n3<n2 and n1<n3:
    print(1)
    print(3)
    print(2)
elif n2<n1 and n2<n3 and n1<n3:
    print(2)
    print(1)
    print(3)
elif n2<n1 and n2<n3 and n3<n1:
    print(2)
    print(3)
    print(1)
elif n3<n1 and n1<n2:
    print(3)
    print(1)
    print(2)
elif n3<n1 and n2<n1 and n3<n2:
    print(3)
    print(2)
    print(1)