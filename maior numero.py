numeros=list(map(int,input().split()))
tamN=len(numeros)
maior=[]
for k in range(len(numeros)-1):
    if numeros[k]>numeros[k+1]:
        maior.append(numeros[k])
maior.sort()
print(maior[-1])