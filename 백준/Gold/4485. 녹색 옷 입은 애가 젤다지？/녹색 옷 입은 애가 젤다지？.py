# 4485. 녹색 옷 입은 애가 젤다지?
import heapq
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

    visited = [[False] * N for _ in range(N)]

    pq = []
    heapq.heappush(pq, (mat[0][0], 0, 0))

    answer = 0

    while pq:
        score, x, y = heapq.heappop(pq)

        if x == N - 1 and y == N - 1:
            answer = score
            break

        if visited[x][y]: continue
        visited[x][y] = True

        # 상
        if x > 0:
            heapq.heappush(pq, (score + mat[x-1][y], x-1, y))

        # 하
        if x < N-1:
            heapq.heappush(pq, (score + mat[x+1][y], x+1, y))

        # 좌
        if y > 0:
            heapq.heappush(pq, (score + mat[x][y-1], x, y-1))

        # 우
        if y < N-1:
            heapq.heappush(pq, (score + mat[x][y+1], x, y+1))

    print("Problem %d: %d" % (order, answer))
