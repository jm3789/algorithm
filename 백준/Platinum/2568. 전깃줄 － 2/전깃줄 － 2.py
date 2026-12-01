# 2568. 전깃줄 - 2
import bisect

# 입력
N = int(input())
l = []
for i in range(N):
    a, b = map(int, input().split())
    l.append((a, b))

# 첫번째 전봇대 기준으로 정렬
l.sort()

# 두번째 전봇대 기준으로 lis의 길이(= tail의 길이) 구하기
# 같은 전봇대에서 중복된 번호가 없으므로 bisect_left / right 상관없이 사용가능
idx_list = []
tail = []
for t in l:
    now = t[1]
    if not tail:
        tail.append(now)
        idx_list.append(0)
    else:
        idx = bisect.bisect_right(tail, now)
        if idx == len(tail):
            tail.append(now)
        else:
            tail[idx] = now
        idx_list.append(idx)

# 역추적
num = len(tail)-1
for i in range(N-1, -1, -1):
    if idx_list[i] == num:
        l.pop(i)
        num -= 1

# 출력
print(len(l))
for t in l:
    print(t[0])