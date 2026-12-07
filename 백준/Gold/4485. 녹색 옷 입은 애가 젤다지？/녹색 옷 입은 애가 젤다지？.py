import sys
from collections import deque

input = sys.stdin.readline

order = 0

while True:
    order += 1
    N = int(input())
    if N == 0: break
    mat = []
    for _ in range(N):
        mat.append(list(map(int, input().split())))

    best = [[float('inf')] * N for _ in range(N)]

    queue = deque()
    best[0][0] = mat[0][0]
    queue.append((0, 0, mat[0][0]))

    while queue:
        x, y, score = queue.popleft()
        if score != best[x][y]:
            continue

        # 상
        if x > 0 and score + mat[x-1][y] < best[x-1][y]:
            best[x-1][y] = score + mat[x-1][y]
            queue.append((x-1, y, best[x-1][y]))

        # 하
        if x < N-1 and score + mat[x+1][y] < best[x+1][y]:
            best[x+1][y] = score + mat[x+1][y]
            queue.append((x+1, y, best[x+1][y]))

        # 좌
        if y > 0 and score + mat[x][y-1] < best[x][y-1]:
            best[x][y-1] = score + mat[x][y-1]
            queue.append((x, y-1, best[x][y-1]))

        # 우
        if y < N-1 and score + mat[x][y+1] < best[x][y+1]:
            best[x][y+1] = score + mat[x][y+1]
            queue.append((x, y+1, best[x][y+1]))

    print("Problem %d: %d" % (order, best[N-1][N-1]))
