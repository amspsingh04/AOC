with open("i05.txt") as f:
    l = f.read().split()

def press(i, s):
    s = s.strip("[]")
    if s == "bksp":
        return i // 10
    if s == "oct":
        return int(oct(i)[2:])
    if s.startswith("*"):
        return i * int(s[1:])
    if s.startswith("/"):
        return i // int(s[1:])
    if "->" in s:
        a, b = s.split("->")
        return int(str(i).replace(a, b))
    if i == 0:
        return int(s)
    return int(str(i) + s)

nums = {0}
lvl = [0]
for _ in range(3):
    nxt = []
    for j in lvl:
        for k in l:
            nv = press(j, k)
            if nv not in nums:
                nums.add(nv)
                nxt.append(nv)
    lvl = nxt
print(sum(nums))

nums = {0}
lvl = [0]
while lvl:
    nxt = []
    for j in lvl:
        for k in l:
            nv = press(j, k)
            if nv > 9999:
                continue
            if nv not in nums:
                nums.add(nv)
                nxt.append(nv)
    lvl = nxt
print(sum(nums))