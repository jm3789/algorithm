# 2166. 다각형의 면적
N = int(input())
x1, y1 = map(int, input().split())
answer = 0

x2, y2 = map(int, input().split())
for _ in range(N-2):
    x3, y3 = map(int, input().split())
    answer += ((x2-x1)*(y3-y1) - (y2-y1)*(x3-x1))   # 삼각형의 면적: (x2-x1, y2-y1)과 (x3-x1, y3-y1)의 외적 * 0.5
    x2, y2 = x3, y3

answer = abs(answer) / 2
print(round(answer, 1))