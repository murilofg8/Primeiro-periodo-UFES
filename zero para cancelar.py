n = int(input())  # Lê a quantidade de números
pilha = []

for _ in range(n):
    x = int(input())
    if x == 0:
        if pilha:  # Garante que há algo para remover
            pilha.pop()
    else:
        pilha.append(x)

print(sum(pilha))
