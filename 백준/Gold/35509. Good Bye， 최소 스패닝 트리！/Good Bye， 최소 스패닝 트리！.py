# 35509. D. Good Bye, 최소 스패닝 트리!

# MST는 항상 MBST임
print("NO")

import sys
input = sys.stdin.readline

# MBST이면서 MST가 아닌 것이 있는가?
# -> 가중치의 최댓값이 최소이면서 MST가 아닌 것을 아무거나 한 개만 찾아서 출력

N, M = map(int, input().split())

edges = []
for i in range(M):
    u, v, w = map(int, input().split())
    edges.append((w, u, v, i+1))
edges.sort()

# 크루스칼로 MST 만들기

# union by size
parent = [x for x in range(N+1)]
size = [1 for _ in range(N+1)]

def find(x):
    while x != parent[x]:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(a, b):
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]
    size[b] = 0

mst_sum = 0  # MST에서의 간선 가중치 총합
max_weight = 0  # 간선 가중치의 최댓값
mst_cnt = 0

for w, u, v, edge_num in edges:
    a, b = find(u), find(v)
    if a == b: continue
    union(a, b)
    mst_sum += w
    max_weight = max(max_weight, w)
    mst_cnt += 1
    if mst_cnt == N-1: break

# max_weight보다 큰 간선들을 제외하고, 나머지 간선들 중 큰 순서대로 스패닝 트리를 만든 후 총합이 MST보다 큰지 판별함
# union by size
parent = [x for x in range(N+1)]
size = [1 for _ in range(N+1)]

mbst = []
mbst_sum = 0

for w, u, v, edge_num in reversed(edges):
    if w > max_weight: continue
    a, b = find(u), find(v)
    if a == b: continue
    union(a, b)
    mbst.append(edge_num)
    mbst_sum += w
    if len(mbst) == N-1: break

if mst_sum < mbst_sum:
    print("YES")
    for edge_num in mbst:
        print(edge_num)
else:
    print("NO")