# 2668. 숫자고르기
# DFS
N = int(input())
l = [0]
for i in range(N):
    l.append(int(input()))

done = [False] * (N+1)  # 사이클에 포함되었다는 사실을 기록

# n에서 시작하는 사이클을 찾음
# 사이클이 존재하면 해당 숫자들을 list로 반환, 없으면 False 반환
def find_cycle(n, now_cycle):
    now_cycle.append(n)

    # 다음 숫자가 이미 다른 사이클에 포함되어 있는 경우: False 반환
    if done[n] is True:
        return False

    # 다음 숫자가 현재 탐색 중인 사이클에 없는 경우: 이어서 탐색하기
    if l[n] not in now_cycle:
        return find_cycle(l[n], now_cycle)

    # 다음 숫자가 이미 방문한 숫자라면
    # 해당 숫자부터 끝까지가 cycle을 이루므로 슬라이싱해서 반환
    idx = now_cycle.index(l[n])
    return now_cycle[idx:]

for i in range(1, N+1):
    # 이미 사이클에 포함된 숫자인 경우 탐색하지 않음
    if done[i] is True:
        continue

    result = find_cycle(i, [])

    # 사이클을 못 찾은 경우(False)
    if result is False:
        continue

    # 사이클을 찾은 경우, 사이클에 포함되어있는 숫자들을 True로 만들기
    for n in result:
        done[n] = True

true_list = []
for i in range(N+1):
    if done[i] is True:
        true_list.append(i)

print(len(true_list))
for n in true_list:
    print(n)
