# 20303. 할로윈의 양아치
import sys

input = sys.stdin.readline

N, M, K = map(int, input().split())

parent = [i for i in range(N+1)]
size = [1 for _ in range(N+1)]

candy = list(map(int, input().split()))
candy.insert(0, 0)

def find(a):
    while a != parent[a]:
        parent[a] = parent[parent[a]]
        a = parent[a]
    return a

def union(a, b):
    a, b = find(a), find(b)
    if a == b:
        return
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]
    size[b] = 0

# union find
for _ in range(M):
    a, b = map(int, input().split())
    union(a, b)

# 모든 노드의 부모를 최종 루트로 갱신
for i in range(1, N+1):
    parent[i] = find(i)

# 배낭
# v: 각 그룹이 가진 사탕 수
# w: 각 그룹에 속한 아이들의 수

candys = [0 for _ in range(N+1)]
for i in range(1, N+1):
    union_num = parent[i]
    candys[union_num] += candy[i]
v = [x for x in candys if x != 0]
w = [x for x in size if x != 0][1:]

# 아이들 수는 K 미만 -> 얻을 수 있는 최대 사탕의 수 출력하기
# 가로줄: 아이들 수(0명에서 K-1명까지)
# 세로줄: 해당 번째 그룹까지 고려함
dp = [0 for _ in range(K)]
for i in range(len(v)):
    for j in range(K-1, -1, -1):
        if j-w[i] >= 0:
            dp[j] = max(dp[j], dp[j-w[i]] + v[i])

print(dp[K-1])
