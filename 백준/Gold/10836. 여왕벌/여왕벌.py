# 10836. 여왕벌
import sys
input = sys.stdin.readline

M, N = map(int, input().split())

# 차분 배열 만들기
diff = [0] * (M*2-1)
for _ in range(N):
    cnt_0, cnt_1, cnt_2 = map(int, input().split())
    if cnt_0 < M*2-1:
        diff[cnt_0] += 1
    if cnt_0 + cnt_1 < M*2-1:
        diff[cnt_0 + cnt_1] += 1

# 차분배열의 누적합 계산
prefix = [0] * (M*2-1)
prefix[0] = diff[0]
for i in range(1, M * 2 - 1):
    prefix[i] = prefix[i-1] + diff[i]

# 왼쪽 경계+위쪽 경계 애벌레의 최종 크기
edge_sizes = [1 + x for x in prefix]

# 출력
left = edge_sizes[:M][::-1]  # 왼쪽 경계
top = edge_sizes[M - 1:]  # 위쪽 경계
top_str = ' '.join(map(str, top[1:]))
for i in range(M):
    print(f"{left[i]} {top_str}")