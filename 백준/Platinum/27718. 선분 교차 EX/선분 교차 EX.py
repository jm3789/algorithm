# 27718. 선분 교차 EX
import sys

input = sys.stdin.readline

N = int(input())
lines = []
for _ in range(N):
    x1, y1, x2, y2 = map(int, input().split())
    lines.append((x1, y1, x2, y2))

# 결과 행렬
answer = [[0 for _ in range(N)] for _ in range(N)]

def ccw(p1, p2, p3):
    v1 = (p2[0]-p1[0], p2[1]-p1[1])
    v2 = (p3[0]-p1[0], p3[1]-p1[1])
    return v1[0]*v2[1] - v1[1]*v2[0]

# 점이 양끝점의 안에 들어있는가? (같은 것 허용 x)
def inside_p(p1, p2, p):
    if p1[0] == p2[0] == p[0]:
        return min(p1[1], p2[1]) < p[1] < max(p1[1], p2[1])
    return min(p1[0], p2[0]) < p[0] < max(p1[0], p2[0])


for i in range(N):
    for j in range(i, N):
        if i == j:
            result = 3
        else:
            x1, y1, x2, y2 = lines[i]
            x3, y3, x4, y4 = lines[j]
            p1 = (x1, y1)
            p2 = (x2, y2)
            p3 = (x3, y3)
            p4 = (x4, y4)

            a = ccw(p1, p2, p3)
            b = ccw(p1, p2, p4)
            c = ccw(p3, p4, p1)
            d = ccw(p3, p4, p2)

            result = -1

            if a == 0 and b == 0 and c == 0 and d == 0:  # 일직선임
                if inside_p(p1, p2, p3) or inside_p(p1, p2, p4) or inside_p(p3, p4, p1) or inside_p(p3, p4, p2):
                    result = 3
                elif len({p1, p2, p3, p4}) == 2:
                    result = 3
                elif len({p1, p2, p3, p4}) == 3:
                    result = 1
                else:
                    result = 0
            else:  # 일직선이 아님
                ccw1 = a * b
                ccw2 = c * d

                if ccw1 > 0 or ccw2 > 0:  # 교점이 없음
                    result = 0
                elif ccw1 == 0 or ccw2 == 0:  #
                    result = 1
                else:  # 교차함
                    result = 2
        # 선분 교차 결과는 대칭
        answer[i][j] = result
        answer[j][i] = result

for row in answer:
    print(''.join(map(str, row)))