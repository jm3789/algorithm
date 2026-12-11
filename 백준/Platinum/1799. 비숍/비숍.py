# 1799. 비숍

# 이전 방법: 비숍을 놓을 수 있는지 체크할 때마다 기존 비숍을 모두 순회함

# 흑백은 서로 영향 안주기 때문에 따로 계산해서 더할 수 있다
# 비숍 배치 가능 여부: 결국 각 대각선의 점유여부만 관리하면 되기 때문에 1차원 배열 2개로 관리할 수 있다.
# visited1 리스트: x+y 값이 같은 대각선들의 점유여부
# visited2 리스트: (직접 식 만들어보기) 값이 같은 대각선들의 점유여부
# 각 칸이 어느 대각선에 속했는지를 두 값으로 식별해낼 수 있다
# 두 개의 visited 리스트 참조객체를 재귀 돌 때마다 전달한다. 리스트 복사하지 않아야 하기 때문에 재귀호출이 끝나면 복구해줘야 함

N = int(input())
mat = []
for i in range(N):
    mat.append(list(map(int, input().split())))

# 대각선 1 (x+y -> 0에서 2(N-1)까지)
visited1 = [False for _ in range(2*N-1)]  # x+y
# 대각선 2 (x-y -> -(N-1)에서 N-1까지
visited2 = [False for _ in range(2*N-1)]  # x-y + (N-1)

# 현재 비숍이 놓인 개수 + 다음에 살펴볼 좌표를 dfs에 넣어준다
def dfs(color, n, x, y, visited1, visited2):
    global res
    if color == "black":
        if x % 2 == 0:
            if y >= N:
                x += 1
                y = 1
        else:  # x % 2 == 1
            if y >= N:
                x += 1
                y = 0

    else:  # color == "white"
        if x % 2 == 0:
            if y >= N:
                x += 1
                y = 0
        else:  # x % 2 == 1
            if y >= N:
                x += 1
                y = 1

    if x == N:
        res = max(res, n)
        return
    # (x, y)에 비숍을 놓을 수 있는지 여부를 판단
    if mat[x][y] == 1 and not visited1[x+y] and not visited2[x-y + (N-1)]:
        visited1[x+y] = True
        visited2[x-y + (N-1)] = True
        dfs(color, n+1, x, y+2, visited1, visited2)
        # 호출 후에는 방문배열 상태를 복구시켜놓기
        visited1[x+y] = False
        visited2[x-y + (N-1)] = False
    dfs(color, n, x, y+2, visited1, visited2)

answer = 0

res = 0
dfs("black", 0, 0, 0, visited1, visited2)
answer += res
res = 0
dfs("white", 0, 0, 1, visited1, visited2)
answer += res
print(answer)
