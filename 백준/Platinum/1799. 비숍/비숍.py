# 1799. 비숍

# dfs를 대각선 기준으로 한다
# 각 칸이 어느 대각선에 속했는지는 x+y 값, x-y + (N-1) 값으로 식별해낼 수 있다
# d1_group 2차원 리스트: x+y 값이 같은 대각선들 모음
# visited_d2 리스트: x-y + (N-1) 값이 같은 대각선들의 점유여부
# 리스트 복사하지 않아야 하기 때문에 재귀호출이 끝나면 복구해줘야 함

# 흑백은 서로 영향 안주기 때문에 따로 계산해서 더할 수 있다

N = int(input())
mat = []
for i in range(N):
    mat.append(list(map(int, input().split())))

# 대각선 1 (x+y -> 0에서 2(N-1)까지)
d1_group = [[] for _ in range(2*N-1)]  # x+y

for x in range(N):
    for y in range(N):
        d1_group[x+y].append((x, y))

# 대각선 2 (x-y -> -(N-1)에서 N-1까지
visited_d2 = [False for _ in range(2*N-1)]  # x-y + (N-1)

# 현재 비숍이 놓인 개수 + 다음에 살펴볼 대각선1 을 dfs에 넣어준다
def dfs(n, d1):
    global res

    if d1 >= len(d1_group):
        res = max(res, n)
        return

    dfs(n, d1 + 2)

    for x, y in d1_group[d1]:
        d2 = x-y + (N-1)
        if mat[x][y] == 1 and not visited_d2[d2]:
            visited_d2[d2] = True
            dfs(n+1, d1+2)
            visited_d2[d2] = False

answer = 0

# 검은색
res = 0
x, y = 0, 0
dfs(0, x+y)
answer += res

# 하얀색
res = 0
x, y = 0, 1
dfs(0, x+y)
answer += res

print(answer)
