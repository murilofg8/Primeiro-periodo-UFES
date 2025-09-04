# Inicializa contador de erros
erros = 0

# Loop para ler os chutes de Cino
while True:
    chute = int(input())
    if chute == 2018:
        break
    erros += 1

# Exibe o número de erros
print(erros)
