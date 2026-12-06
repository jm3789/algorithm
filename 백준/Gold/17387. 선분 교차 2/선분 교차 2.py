# 17387. 선분 교차 2

x1, y1, x2, y2 = map(int, input().split())
x3, y3, x4, y4 = map(int, input().split())

p1 = [x1, y1]
p2 = [x2, y2]
p3 = [x3, y3]
p4 = [x4, y4]

def ccw(p1, p2, p3):
    v1 = (p2[0]-p1[0], p2[1]-p1[1])
    v2 = (p3[0]-p1[0], p3[1]-p1[1])
    return v1[0]*v2[1] - v1[1]*v2[0]

# 1. 세 점이 일직선 위에 있어야 한다.
# 2. 점이 양끝점 사이에 있어야 한다.
def including_p(p1, p2, p):
    if ccw(p1, p2, p) != 0:
        return False
    return (min(p1[0], p2[0]) <= p[0] <= max(p1[0], p2[0])
            and min(p1[1], p2[1]) <= p[1] <= max(p1[1], p2[1]))

# 교차하는 경우
if ccw(p1, p2, p3) * ccw(p1, p2, p4) < 0 and ccw(p3, p4, p1) * ccw(p3, p4, p2) < 0:
    print(1)
# 교차하지 않는경우
else:
    # 한 점이라도 닿는지 확인
    if including_p(p1, p2, p3) or including_p(p1, p2, p4) or including_p(p3, p4, p1) or including_p(p3, p4, p2):
        print(1)
    else:
        print(0)