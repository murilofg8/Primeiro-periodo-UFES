N = int(input())
botoes = list(map(int, input().split()))

# Estado inicial das lâmpadas
A = 0
B = 0

# Processamento dos botões
for botao in botoes:
    if botao == 1:
        A = 1 - A
    elif botao == 2:
        A = 1 - A
        B = 1 - B

# Impressão do resultado
print(A)
print(B)