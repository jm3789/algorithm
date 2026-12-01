# 28707. 배열 정렬
# 다익스트라
import heapq

N = int(input())
A = list(map(int, input().split()))
M = int(input())
jojak = []
for _ in range(M):
    jojak.append(tuple(list(map(int, input().split()))))

def is_sorted(t):
    for i in range(len(t) - 1):
        if t[i] > t[i + 1]:
            return False
    return True

def swapped_status(t, i, j):
    l = list(t)
    l[i], l[j] = l[j], l[i]
    return tuple(l)

pq = []
heapq.heappush(pq, (0, tuple(A)))  # (필요한 cost, 상태)

visited = set()
answer = -1

while pq:
    cost, status = heapq.heappop(pq)
    if status not in visited:
        if is_sorted(status):
            answer = cost
            break
        visited.add(status)
        for i, j, c in jojak:
            new_status = swapped_status(status, i - 1, j - 1)
            if new_status not in visited:
                heapq.heappush(pq, (cost + c, new_status))

print(answer)
