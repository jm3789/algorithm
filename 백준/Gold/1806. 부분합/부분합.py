# 1806. 부분합
# 투포인터
N, M = map(int, input().split())

l = list(map(int, input().split()))

left = 0
right = 0
total = 0
answer = float('inf')

while right < N:
    total += l[right]  # 구간의 합에 오른쪽원소만큼 더하기
    while total >= M:  # 구간의 합이 M보다 크거나 같으면 왼쪽원소만큼 빼주고 왼쪽포인터 이동
        answer = min(answer, right-left+1)
        total -= l[left]
        left += 1
    right += 1  # 오른쪽 포인터 이동

print(answer if answer != float('inf') else 0)