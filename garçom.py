bandejas=int(input())
coposquebrados=0
for k in range(bandejas):
    a,b=map(int,input().split(' '))
    if a>b:
        coposquebrados += b
print(coposquebrados)