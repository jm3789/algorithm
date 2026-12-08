# 28703. Double It

import heapq

N = int(input())
l = list(map(int, input().split()))

pq_min = []
for n in l:
    heapq.heappush(pq_min, n)

biggest = max(l)
min_diff = float('inf')

mark = 0
while mark < N:
    now_num = heapq.heappop(pq_min)
    now_diff = biggest - now_num
    if now_diff < min_diff:
        min_diff = now_diff
        mark = 0
    else:
        mark += 1
    heapq.heappush(pq_min, now_num*2)
    biggest = max(biggest, now_num*2)

print(min_diff)