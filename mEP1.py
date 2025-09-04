######################################################
# Programção I / Programação Funcional (2025/1)
# miniEP1 - Avatar: A Lenda de Aang
# Nome:Murilo Farias Guimarães
# Matrícula:2025100244
######################################################

######################################################
# LEMBRE-SE:
# - Não é permitido usar estruturas de repetição,
#   variáveis globais, funções impuras e operações
#   que não sejam do Paradigma Funcional.
# - Caso precise, você PODE criar outras funções;
# - Você PODE adicionar os parâmetros que achar 
#   necessários na função 'realizaTreinamentoAvatar';
# - Não é permitido alterar o código da função 'main';
#
# Dica: Leia o docstring de cada função para saber o
#       que cada uma deve fazer e retornar.
######################################################

def realizaTreinamentoAvatar(agua=0,fogo=0,terra=0,ar=0):
    elemento=input("qual elemento deseja treinar? ").strip()
    if elemento=="FIM":
        if agua>0 and fogo>0 and terra>0 and ar>0:
            print("Pontuacao Final")
            print(f"Agua: {agua:.1f}")
            print(f"Terra: {terra:.1f}")
            print(f"Fogo: {fogo:.1f}")
            print(f"Ar: {ar:.1f}")
            return True
        else:
            print("Pontuacao Final")
            print(f"Agua: {agua:.1f}")
            print(f"Terra: {terra:.1f}")
            print(f"Fogo: {fogo:.1f}")
            print(f"Ar: {ar:.1f}")
            return False
    else:
        if elemento=="AGUA":
            pontos=float(input("quantos pontos deseja treinar para esse elemento?"))
            agua=agua+pontos
            fogo=fogo-(pontos/2)
            if fogo<0:
                fogo=0
                return realizaTreinamentoAvatar(agua,fogo,terra,ar)
            else:
                return realizaTreinamentoAvatar(agua,fogo,terra,ar)
        elif elemento=="FOGO":
            pontos=float(input("quantos pontos deseja treinar para esse elemento?"))
            fogo=fogo+pontos
            agua=agua-(pontos/2)
            if agua<0:
                agua=0
                return realizaTreinamentoAvatar(agua,fogo,terra,ar)
            else:
                return realizaTreinamentoAvatar(agua,fogo,terra,ar)
        elif elemento=="TERRA":
            pontos=float(input("quantos pontos deseja treinar para esse elemento?"))
            terra=terra+pontos
            ar=ar-(pontos/2)
            if ar<0:
                ar=0
                return realizaTreinamentoAvatar(agua,fogo,terra,ar)
            else:
                return realizaTreinamentoAvatar(agua,fogo,terra,ar)
        elif elemento=="AR":
            pontos=float(input("quantos pontos deseja treinar para esse elemento?"))
            ar=ar+pontos
            terra=terra-(pontos/2)
            if terra<0:
                terra=0
                return realizaTreinamentoAvatar(agua,fogo,terra,ar)
            else:
                return realizaTreinamentoAvatar(agua,fogo,terra,ar)
        else:
            return realizaTreinamentoAvatar(agua,fogo,terra,ar)


   # """
   # Função responsável pela leitura dos dados e cálculo da pontuação do treinamento do Avatar. 
   # A função deve retornar True se o treinamento foi realizado com sucesso e False, caso contrário. 
   # """
    
    

######################################################
## NÃO ALTERE O CÓDIGO DA FUNÇÃO 'main'             ##
######################################################
def main():
    treinamentoAvatar = realizaTreinamentoAvatar()
    if treinamentoAvatar == True:
        print("Treinamento realizado com sucesso.")
    elif treinamentoAvatar == False:
        print("Realize mais treinamentos.")
    else:
        print("ERRO: A implementação da função 'realizaTreinamentoAvatar' possui algum erro")

main()
