# 2887. 행성 터널
# 크루스칼 union-find

import heapq

N = int(input())

x_list = []
y_list = []
z_list = []

for i in range(N):
    x, y, z = map(int, input().split())
    x_list.append((x, i))
    y_list.append((y, i))
    z_list.append((z, i))

x_list.sort()
y_list.sort()
z_list.sort()

pq = []

for i in range(N-1):
    x1, num1 = x_list[i]
    x2, num2 = x_list[i+1]
    if num1 > num2:
        num1, num2 = num2, num1
    heapq.heappush(pq, (abs(x1-x2), num1, num2))
    y1, num1 = y_list[i]
    y2, num2 = y_list[i+1]
    if num1 > num2:
        num1, num2 = num2, num1
    heapq.heappush(pq, (abs(y1-y2), num1, num2))
    z1, num1 = z_list[i]
    z2, num2 = z_list[i+1]
    if num1 > num2:
        num1, num2 = num2, num1
    heapq.heappush(pq, (abs(z1-z2), num1, num2))

parent = [i for i in range(N)]

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

def union(p1, p2):
    root1 = find(p1)
    root2 = find(p2)

    parent[root2] = root1

cnt = 0
answer = 0

while pq:
    cost, p1, p2 = heapq.heappop(pq)
    if find(p1) == find(p2):
        continue
    union(p1, p2)
    cnt += 1
    answer += cost
    if cnt == N-1:
        break

print(answer)