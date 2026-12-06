# 2162. 선분 그룹
import sys
input = sys.stdin.readline

N = int(input())
lines = []
for _ in range(N):
    x1, y1, x2, y2 = map(int, input().split())
    lines.append((x1, y1, x2, y2))

def ccw(p1, p2, p3):
    v1 = (p2[0]-p1[0], p2[1]-p1[1])
    v2 = (p3[0]-p1[0], p3[1]-p1[1])
    return v1[0]*v2[1] - v1[1]*v2[0]

# 점이 양끝점 사이에 있는지?
def including_p(p1, p2, p):
    return (min(p1[0], p2[0]) <= p[0] <= max(p1[0], p2[0])
            and min(p1[1], p2[1]) <= p[1] <= max(p1[1], p2[1]))

def is_cross(p1, p2, p3, p4):
    ccw1 = ccw(p1, p2, p3) * ccw(p1, p2, p4)
    ccw2 = ccw(p3, p4, p1) * ccw(p3, p4, p2)
    if ccw1 > 0 or ccw2 > 0:
        return False
    if ccw1 == 0 and ccw2 == 0:
        if including_p(p1, p2, p3) or including_p(p1, p2, p4) or including_p(p3, p4, p1) or including_p(p3, p4, p2):
            return True
        return False
    return True

parent = [i for i in range(N)]
size = [1 for i in range(N)]

def find(a):
    while parent[a] != a:
        parent[a] = parent[parent[a]]
        a = parent[a]
    return a

def union(a, b):
    a, b = find(a), find(b)
    if a == b:
        return
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]
    size[b] = 0

for i in range(N):
    x1, y1, x2, y2 = lines[i]
    p1 = (x1, y1)
    p2 = (x2, y2)
    for j in range(i + 1, N):
        x1, y1, x2, y2 = lines[j]
        p3 = (x1, y1)
        p4 = (x2, y2)
        if is_cross(p1, p2, p3, p4):
            union(i, j)

d = {}
for i in range(N):
    p = find(i)
    if p in d:
        d[p] += 1
    else:
        d[p] = 1

print(len(d))
print(max(d.values()))