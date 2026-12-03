isbn = input()

s = 0
w = [1, 3]
idx = 0
lost_idx = 0
for c in isbn[:-1]:
    if c == '*':
        lost_idx = idx
    else:
        c = int(c)
        s += w[idx % 2] * c
    idx += 1

ans = 0
while True:
    if (s + ans * w[lost_idx % 2]) % 10 == (10 - int(isbn[-1])) % 10:
        print(ans)
        break
    ans += 1
