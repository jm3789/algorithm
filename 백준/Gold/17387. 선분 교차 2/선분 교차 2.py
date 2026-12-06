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

# 점이 양끝점 사이에 있는가?
def including_p(p1, p2, p):
    if ccw(p1, p2, p) != 0:
        return False
    return (min(p1[0], p2[0]) <= p[0] <= max(p1[0], p2[0])
            and min(p1[1], p2[1]) <= p[1] <= max(p1[1], p2[1]))

ccw1 = ccw(p1, p2, p3) * ccw(p1, p2, p4)
ccw2 = ccw(p3, p4, p1) * ccw(p3, p4, p2)

if ccw1 > 0 or ccw2 > 0:
    print(0)
elif ccw1 == 0 and ccw2 == 0:
    if including_p(p1, p2, p3) or including_p(p1, p2, p4) or including_p(p3, p4, p1) or including_p(p3, p4, p2):
        print(1)
    else:
        print(0)
else:
    print(1)