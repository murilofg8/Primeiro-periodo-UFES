n=int(input())
lista=list(map(int,input().split()))
tamL=len(lista)
contagem=0
for k in range(tamL-2):
    if lista[k]==1 and lista[k+1]==0 and lista[k+2]==0:
        contagem+=1

print(contagem)
