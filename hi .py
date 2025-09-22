n=int(input())
a=list(map(int,input().split()))[:n]
b=[0]
for i in range(1,n+1):
    x=a[i-1]+b[i-1]
    b.append(x)

q=int(input())
for qq in range(q):
    l,r=map(int,input().split())
    print(b[r]-b[l-1])








