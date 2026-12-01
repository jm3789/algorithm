# 1327. 소트 게임
# 큐에 (현재 뒤집기 횟수, 수열 상태) 튜플로 저장
# 이미 방문(visited)했던 수열은 큐에 추가하지 않음
from collections import deque

N, K = map(int, input().split())
l = list(map(int, input().split()))
queue = deque()
queue.append((0, l))

def is_sorted(l):
    for i in range(len(l) - 1):
        if l[i] > l[i + 1]:
            return False
    return True

def swap(l, i, j):
    l[i:j+1] = l[i:j+1][::-1]

answer = -1
visited = set()
visited.add(tuple(l))

while queue:
    t = queue.popleft()
    now_cnt = t[0]
    now_l = t[1]
    if is_sorted(now_l):
        answer = now_cnt
        break
    for i in range(len(now_l)-(K-1)):
        new_l = now_l.copy()
        swap(new_l, i, i+K-1)
        # 이미 방문했던 수열은 다시 큐에 추가하지 않음
        if tuple(new_l) not in visited:
            queue.append((now_cnt+1, new_l))
            visited.add(tuple(new_l))

print(answer)
