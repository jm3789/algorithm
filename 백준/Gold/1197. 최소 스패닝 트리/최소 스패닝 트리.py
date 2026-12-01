# 1197. 최소 스패닝 트리
# 크루스칼

import heapq

pq = []
V, E = map(int, input().split())
for _ in range(E):
    A, B, C = map(int, input().split())
    heapq.heappush(pq, (C, A, B))

answer = 0
parents = [i for i in range(V+1)]

sizes = [1] * (V+1)  # union by size

def find(a):
    if parents[a] == a:
        return a
    parents[a] = find(parents[a])
    return parents[a]

def union(a, b):
    a, b = find(a), find(b)
    if sizes[a] < sizes[b]:
        a, b = b, a
    parents[b] = a
    sizes[a] += sizes[b]

while pq:
    C, A, B = heapq.heappop(pq)
    if find(A) == find(B):
        continue
    else:
        union(A, B)
        answer += C

print(answer)
