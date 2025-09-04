import math

# Leitura do número
X = int(input())

# Conjunto para armazenar os divisores
divisores = set()

# Verifica até a raiz quadrada de X
for i in range(1, int(math.isqrt(X)) + 1):
    if X % i == 0:
        divisores.add(i)
        divisores.add(X // i)

# Converte para lista, ordena e imprime
print(' '.join(str(d) for d in sorted(divisores)))