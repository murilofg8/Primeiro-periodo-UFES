N = int(input())  # número de dias
soma = 0
dias = 0

for _ in range(N):
    acessos = int(input())
    soma += acessos
    dias += 1
    if soma >= 1000000:
        break

print(dias)