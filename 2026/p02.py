s = "roygbv"

with open("i02.txt") as f:
    l = f.read().strip()

i = 0
ctr = 0
for ch in l:
    while True:
        i=(i+1)%len(s)
        ctr+=1
        if s[i]==ch:
            break
print(ctr)

order = s[0] + s[:0:-1]  
l = "".join(sorted(l, key=order.index))

i = 0
ctr = 0
for ch in l:
    while True:
        i=(i+1)%len(s)
        ctr+=1
        if s[i]==ch:
            break
print(ctr)