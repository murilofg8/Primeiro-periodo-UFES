######################################################
# Programção I / Programação Funcional (2025/1)
# miniEP2 - Cofrinho Digital
# Nome: Murilo Farias Guimarães
# Matrícula: 2025100244
######################################################

######################################################
# LEMBRE-SE:
# - Não é permitido usar estruturas de repetição,
#   variáveis globais, funções impuras e operações
#   que não sejam do Paradigma Funcional.
# - Você pode criar quantas funções achar necessário;
# - Você deve criar a função 'main';
# - Leia atentamente as observações do miniEP.
#
######################################################

def caixaeletronico(n, saldo=0, estoque=[0]*101):
    operacao = input("qual operação deseja realizar? ").strip().upper()

    if operacao == "DEPOSITO":
        saldo, estoque = deposito(n, saldo, estoque)
        return caixaeletronico(n, saldo, estoque)

    elif operacao == "SALDO":
        print(f"Saldo: ${saldo}")
        return caixaeletronico(n, saldo, estoque)

    elif operacao == "ESTOQUENOTAS":
        estoquenotas(n, estoque)
        return caixaeletronico(n, saldo, estoque)

    elif operacao == "FIM":
        return  

    else:
        return caixaeletronico(n, saldo, estoque)  


def estoquenotas(notas_validas, estoque, i=0):
    if i == len(notas_validas):
        return
    else:
        nota = notas_validas[i]
        print(f"${nota}: {estoque[nota]}")
        return estoquenotas(notas_validas, estoque, i + 1)


def deposito(n, saldo, estoque):
    nota = int(input())
    if nota < 0:
        return saldo, estoque
    elif nota in n:
        novo_estoque = estoque[:nota] + [estoque[nota] + 1] + estoque[nota+1:]   
        return deposito(n, saldo + nota, novo_estoque)
    else:
        return deposito(n, saldo, estoque)


def leituranotasvalidas(n, i=0, acumuladordenotasvalidas=[]):
    if i == n:
        return acumuladordenotasvalidas
    else:
        nota = int(input())
        return leituranotasvalidas(n, i + 1, acumuladordenotasvalidas + [nota])


def main():
    numerodenotasvalidas = int(input("quantas notas o simulador deverá aceitar: "))
    notasvalidas = leituranotasvalidas(numerodenotasvalidas)
    caixaeletronico(notasvalidas)


main()

    

