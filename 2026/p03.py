with open("i03.txt") as f:
    l = f.read().splitlines()

trees = {(r, c) for r, row in enumerate(l) for c, ch in enumerate(row) if ch == "#"}
pts = list(trees)

n = 0
for i, (r1, c1) in enumerate(pts):
    for r2, c2 in pts[i + 1 :]:
        dr, dc = r2 - r1, c2 - c1
        if dr and dc:
            continue
        for pr, pc in ((-dc, dr), (dc, -dr)):
            if (r1 + pr, c1 + pc) in trees and (r2 + pr, c2 + pc) in trees:
                n += 1
print(n//4)

n = 0
for i, (r1, c1) in enumerate(pts):
    for r2, c2 in pts[i + 1 :]:
        dr, dc = r2 - r1, c2 - c1
        for pr, pc in ((-dc, dr), (dc, -dr)):
            if (r1 + pr, c1 + pc) in trees and (r2 + pr, c2 + pc) in trees:
                n += 1
print(n//4)
