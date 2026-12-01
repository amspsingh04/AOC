from collections import Counter

with open("i01.txt") as f:
    l = list(map(int, f))

d=Counter(l)
i=1
j=1
for k,v in (d.most_common()[0:3]):
    i*=k
print(i)
for k,v in (d.most_common()[:-4:-1]):
    j*=k
print(j)