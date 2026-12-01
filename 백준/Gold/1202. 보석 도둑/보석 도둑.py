import heapq
import bisect
import sys

input = sys.stdin.readline

N, K = map(int, input().split())

pq = []

for i in range(N):
    m ,v = map(int, input().split())
    # 가격 순으로 정렬
    heapq.heappush(pq, (-v, m))

bags = []
for _ in range(K):
    bags.append(int(input()))

bags.sort()

answer = 0
parents = [i for i in range(len(bags)+1)]

def find(x):
    while parents[x] != x:
        parents[x] = parents[parents[x]]
        x = parents[x]
    return x

while pq and bags:
    v, m = heapq.heappop(pq)
    v = -v
    idx = bisect.bisect_left(bags, m)
    idx = find(idx)
    if idx < len(bags):
        answer += v
        parents[idx] = find(idx+1)

print(answer)
