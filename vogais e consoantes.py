palavra=input()
vogais=[]
consoantes=[]
v="aeiou"
for k in palavra:
    if k in v:
        vogais.append(k)
    else:
        consoantes.append(k)
print("Vogais:", ''.join(vogais))
print("Consoantes:", ''.join(consoantes))
