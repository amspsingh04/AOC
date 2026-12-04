
with open("i04.txt") as f:
    l = f.read().splitlines() 
ans=0
for i in l:
    n=len(i)
    for j in range(1,n+1):
        flag=True
        for k in range(j):
            chars = {i[a] for a in range(k,n,j) if i[a]!="?"}
            if len(chars)>1:
                flag=False
                break
        if flag:
            ans+=j
            break
print(ans)

l="".join(l)

n=len(l)
for i in range(1,n+1):
    flag=True
    for j in range(i):
        chars = {l[a] for a in range(j,n,i) if l[a]!="?"}
        if len(chars)>1:
            flag=False
            break
    if flag:
        print(i)
        break
