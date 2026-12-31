# 1562. 계단 수
# DP & 비트마스크

# 길이가 10인 이진수로 변환
def to_bin(n):
    return bin(n)[2:].zfill(10)

# 십진수로 변환
def to_dec(n):
    return int(n, 2)

N = int(input())

mat = [[[0 for _ in range(1024)] for _ in range(10)] for _ in range(N+1)]

for j in range(1, 10):
    s = "0000000000"
    s = s[:j] + '1' + s[j+1:]
    mat[1][j][to_dec(s)] = 1

# mat[i][j][k]: 숫자정보가 k인, 길이는 i고 j로 끝나는 수열의 개수
for i in range(2, N+1):
    for j in range(10):
        for now_idx in range(1024):
            s = to_bin(now_idx)
            s = s[:j] + '1' + s[j+1:]
            new_idx = to_dec(s)
            if j > 0:
                mat[i][j][new_idx] = (mat[i][j][new_idx] +  mat[i-1][j-1][now_idx]) % 1000000000
            if j < 9:
                mat[i][j][new_idx] = (mat[i][j][new_idx] + mat[i-1][j+1][now_idx]) % 1000000000

ans = 0
for j in range(10):
    ans = (ans + mat[N][j][1023]) % 1000000000

print(ans)
