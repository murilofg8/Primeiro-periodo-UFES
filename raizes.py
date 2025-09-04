n=int(input())
k=list(map(float,input().split()))
tam= len(k)
for i in range(len(k)):
    print(f"{k[i]**(1/2):.4f}")