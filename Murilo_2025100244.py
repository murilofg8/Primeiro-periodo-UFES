######################################################
# Programação I / Programação Funcional (2025/1)
# EP1 - Jogo da Velha
# Nome: Murilo Farias Guimarães
# Matrícula: 2025100244
######################################################

import random
from os import system, name

def getMatricula():
    """
    Retorna a matricula do aluno como string
    """
    return "2025100244"

def getNome():
    """
    Retorna o nome completo do aluno
    """
    return "Murilo Farias Guimarães"

def limpaTela():
    if name == 'nt':
        system('cls')
    else:
        system('clear')

def posicoesLivres(tabuleiro, pos=1):
    """Retorna uma lista das posições livres no tabuleiro (recursivo)."""
    if pos > 9:
        return []
    if tabuleiro[pos] == ' ':
        return [pos] + posicoesLivres(tabuleiro, pos + 1)
    return posicoesLivres(tabuleiro, pos + 1)

def fazerJogada(tabuleiro, posicao, simbolo):
    """Retorna uma nova lista (tabuleiro) com a jogada aplicada (pura)."""
    return tabuleiro[:posicao] + [simbolo] + tabuleiro[posicao + 1:]

def verificaVitoria(tabuleiro, simbolo):
    """Verifica se o símbolo venceu no tabuleiro."""
    return (
        (tabuleiro[7] == simbolo and tabuleiro[8] == simbolo and tabuleiro[9] == simbolo) or
        (tabuleiro[4] == simbolo and tabuleiro[5] == simbolo and tabuleiro[6] == simbolo) or
        (tabuleiro[1] == simbolo and tabuleiro[2] == simbolo and tabuleiro[3] == simbolo) or
        (tabuleiro[7] == simbolo and tabuleiro[4] == simbolo and tabuleiro[1] == simbolo) or
        (tabuleiro[8] == simbolo and tabuleiro[5] == simbolo and tabuleiro[2] == simbolo) or
        (tabuleiro[9] == simbolo and tabuleiro[6] == simbolo and tabuleiro[3] == simbolo) or
        (tabuleiro[7] == simbolo and tabuleiro[5] == simbolo and tabuleiro[3] == simbolo) or
        (tabuleiro[1] == simbolo and tabuleiro[5] == simbolo and tabuleiro[9] == simbolo)
    )

def simulaJogada(tabuleiro, posicao, simbolo):
    """Retorna True se a jogada (posicao, simbolo) no tabuleiro leva à vitória."""
    return verificaVitoria(fazerJogada(tabuleiro, posicao, simbolo), simbolo)

def tentaVencer(tabuleiro, simbolo, livres, i=0):
    """
    Procura, entre as posições livres, uma posição que permita vencer.
    Retorna a posição ou None.
    """
    if i >= len(livres):
        return None
    if simulaJogada(tabuleiro, livres[i], simbolo):
        return livres[i]
    return tentaVencer(tabuleiro, simbolo, livres, i + 1)

def escolherEntre(livres, opcoes, i=0):
    """Escolhe a primeira opção de 'opcoes' que esteja em 'livres'."""
    if i >= len(opcoes):
        return None
    if opcoes[i] in livres:
        return opcoes[i]
    return escolherEntre(livres, opcoes, i + 1)

def jogadaComputador(tabuleiro, simboloComputador):
    """
    Recebe o tabuleiro e o simbolo (X ou O) do computador e determina onde o computador deve jogar
    O tabuleiro pode estar vazio (caso o computador seja o primeiro a jogar) ou com algumas posições preenchidas, 
    sendo a posição 0 do tabuleiro descartada.

    Parâmetros:
    tabuleiro: lista de tamanho 10 representando o tabuleiro
    simboloComputador: letra do computador 

    Retorno:
    Posição (entre 1 e 9) da jogada do computador

    Estratégia:
    1) Vencer se possível
    2) Bloquear jogador
    3) Centro (5)
    4) Canto (1,3,7,9)
    5) Lateral (2,4,6,8) / fallback primeira livre
    """
    simboloJogador = 'O' if simboloComputador == 'X' else 'X'
    livres = posicoesLivres(tabuleiro)

    # 1. Vencer
    pos = tentaVencer(tabuleiro, simboloComputador, livres)
    if pos is not None:
        return pos

    # 2. Bloquear
    pos = tentaVencer(tabuleiro, simboloJogador, livres)
    if pos is not None:
        return pos

    # 3. Centro
    if 5 in livres:
        return 5

    # 4. Cantos
    pos = escolherEntre(livres, [1, 3, 7, 9])
    if pos is not None:
        return pos

    # 5. Laterais ou fallback
    pos = escolherEntre(livres, [2, 4, 6, 8])
    if pos is not None:
        return pos

    return livres[0] if livres else None

def mostrarTabuleiro(tabuleiro):
    """
    Exibe o tabuleiro na orientação do teclado numérico:
      7 | 8 | 9
     ---+---+---
      4 | 5 | 6
     ---+---+---
      1 | 2 | 3
    """
    print()
    print(' ' + tabuleiro[7] + ' | ' + tabuleiro[8] + ' | ' + tabuleiro[9])
    print('---+---+---')
    print(' ' + tabuleiro[4] + ' | ' + tabuleiro[5] + ' | ' + tabuleiro[6])
    print('---+---+---')
    print(' ' + tabuleiro[1] + ' | ' + tabuleiro[2] + ' | ' + tabuleiro[3])
    print()

def normalizarLetra(letra):
    """Converte 'x'->'X' e 'o'->'O'"""
    if letra == 'x':
        return 'X'
    if letra == 'o':
        return 'O'
    return letra  # se já for 'X' ou 'O' retorna como está

def escolherLetra():
    """Pergunta ao jogador X ou O — aceita maiúsculo e minúsculo. Mostra mensagem de erro."""
    entrada = input("Você quer ser X ou O? ")
    entrada = normalizarLetra(entrada)
    if entrada not in ['X', 'O']:
        print("Entrada inválida. Digite X ou O (maiúsculo ou minúsculo).")
        return escolherLetra()
    return entrada

def solicitarJogada(tabuleiro):
    """Solicita uma posição válida (1-9) e livre. Mostra mensagem de erro quando inválida."""
    entrada = input("Escolha uma posição (1-9): ")
    if entrada not in ['1','2','3','4','5','6','7','8','9']:
        print("Entrada inválida. Digite um número entre 1 e 9.")
        return solicitarJogada(tabuleiro)
    pos = int(entrada)
    if tabuleiro[pos] != ' ':
        print("Posição ocupada. Escolha outra posição livre.")
        return solicitarJogada(tabuleiro)
    return pos

def tabuleiroCompleto(tabuleiro):
    """Retorna True se não houver posições livres."""
    return posicoesLivres(tabuleiro) == []

def jogar(tabuleiro, turno, simboloJogador, simboloComputador):
    """Controle recursivo do jogo (sem loops)."""
    mostrarTabuleiro(tabuleiro)

    # cheque de término
    if verificaVitoria(tabuleiro, simboloJogador):
        print("Você venceu!")
        return
    if verificaVitoria(tabuleiro, simboloComputador):
        print("O computador venceu!")
        return
    if tabuleiroCompleto(tabuleiro):
        print("Empate!")
        return

    if turno == 'jogador':
        pos = solicitarJogada(tabuleiro)
        novo_tabuleiro = fazerJogada(tabuleiro, pos, simboloJogador)
        jogar(novo_tabuleiro, 'computador', simboloJogador, simboloComputador)
    else:
        pos = jogadaComputador(tabuleiro, simboloComputador)
        # pos pode ser None só se não houver livres; já chequei empate antes
        novo_tabuleiro = fazerJogada(tabuleiro, pos, simboloComputador)
        print("Computador escolheu a posição:", pos)
        jogar(novo_tabuleiro, 'jogador', simboloJogador, simboloComputador)

def main():
    limpaTela()
    tabuleiro = [' '] * 10
    simboloJogador = escolherLetra()
    simboloComputador = 'O' if simboloJogador == 'X' else 'X'
    turnoInicial = random.choice(['jogador', 'computador'])
    print("Quem começa:", turnoInicial)
    jogar(tabuleiro, turnoInicial, simboloJogador, simboloComputador)



################################
## NÃO ALTERE O CÓDIGO ABAIXO ##
################################
if __name__ == "__main__":
    main()
