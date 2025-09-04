palavra=input()
letra=input()
contagem=0
for k in palavra:
    if k in letra:
        contagem+=1
print(contagem)