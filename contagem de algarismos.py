# Lê a quantidade de números que serão fornecidos
N = int(input())

# Inicializa um dicionário para contar os dígitos de 0 a 9
contagem = {str(i): 0 for i in range(10)}

# Lê os N números e conta os dígitos
for _ in range(N):
    numero = input().strip()
    for digito in numero:
        contagem[digito] += 1

# Imprime o resultado no formato pedido
for i in range(10):
    print(f"{i} - {contagem[str(i)]}")
