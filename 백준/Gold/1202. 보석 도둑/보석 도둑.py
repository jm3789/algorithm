import heapq
import sys

input = sys.stdin.readline

N, K = map(int, input().split())

jewels = []
for i in range(N):
    m ,v = map(int, input().split())
    jewels.append((m, v))
jewels.sort()  # 무게 -> 가격 순으로 정렬

bags = []
for _ in range(K):
    bags.append(int(input()))
bags.sort()

answer = 0
idx = 0
pq = []

for bag in bags:
    while idx < len(jewels) and jewels[idx][0] <= bag:
        heapq.heappush(pq, -jewels[idx][1])
        idx += 1
    if pq:
        answer += (-1) * heapq.heappop(pq)

print(answer)