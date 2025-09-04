n1=int(input())
n2=int(input())
lista=[]
if n1<=n2:
    while n1<=n2:
        lista.append(n1)
        n1+=1
else:
    while n2<=n1:
        lista.append(n2)
        n2+=1

print(*lista)