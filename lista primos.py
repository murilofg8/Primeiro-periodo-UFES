def ehprimo(n,nd=1,i=1):
    if nd>2 or n<=1:
        return False
    elif n==i:
        return True
    else:
        if n%i==0:
            return ehprimo(n,nd+1,i+1)
        else:
            return ehprimo(n,nd,i+1)
        
def listaprimos(n,m=[],i=1):
    if n==len(m):
        return m
    else:
        if ehprimo(i):
            return listaprimos(n,m+[i],i+1)
        else:
            return listaprimos(n,m,i+1)
        
def main():
    a=int(input())
    print(listaprimos(a))

main()