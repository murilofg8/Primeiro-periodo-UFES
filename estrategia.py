# Lista de moedas disponíveis, do maior para o menor valor
moedas = [100, 50, 25, 10, 5, 1]

# Lê o valor a ser trocado
V = int(input())

# Variável para contar a quantidade de moedas usadas
quantidade = 0

# Aplica a estratégia gulosa
for moeda in moedas:
    if V >= moeda:
        quantidade += V // moeda   # quantas moedas desse valor podemos usar
        V %= moeda                 # atualiza o valor restante

# Imprime a quantidade mínima de moedas
print(quantidade)

