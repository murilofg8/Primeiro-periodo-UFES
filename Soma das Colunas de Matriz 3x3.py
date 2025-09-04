n=3
M=[]
for i in range(3):
    aux=[]
    for j in range(3):
        l=int(input())
        aux.append(l)
    M.append(aux)

print("Coluna 0:",M[0][0]+M[1][0]+M[2][0])
print("Coluna 1:",M[0][1]+M[1][1]+M[2][1])
print("Coluna 2:",M[0][2]+M[1][2]+M[2][2])

#for i in range(n):
    #for j in range(n):
     #   print(M[i][j],end=' ')
   # print()
