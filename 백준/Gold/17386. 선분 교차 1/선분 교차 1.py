# 17386. 선분 교차 1
# 조건: 세 점이 일직선 위에 있는 경우는 없다.(=외적이 0이 나오는 경우는 없다)

x1, y1, x2, y2 = map(int, input().split())
x3, y3, x4, y4 = map(int, input().split())

v12 = (x2 - x1, y2 - y1)
v13 = (x3 - x1, y3 - y1)
v14 = (x4 - x1, y4 - y1)

v34 = (x4 - x3, y4 - y3)
v31 = (x1 - x3, y1 - y3)
v32 = (x2 - x3, y2 - y3)

def ccw(v1, v2):
    return v1[0]*v2[1] - v1[1]*v2[0]

if ccw(v12, v13) * ccw(v12, v14) < 0 and ccw(v34, v31) * ccw(v34, v32) < 0:
    print(1)
else:
    print(0)
