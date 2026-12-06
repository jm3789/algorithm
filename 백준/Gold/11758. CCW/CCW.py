# 11758. CCW

def ccw(p1, p2, p3):
    v1 = (p2[0]-p1[0], p2[1]-p1[1])
    v2 = (p3[0]-p1[0], p3[1]-p1[1])
    return v1[0]*v2[1] - v1[1]*v2[0]

p1 = tuple(map(int, input().split()))
p2 = tuple(map(int, input().split()))
p3 = tuple(map(int, input().split()))

res = ccw(p1, p2, p3)
if res < 0:
    print(-1)
elif res > 0:
    print(1)
else:
    print(0)