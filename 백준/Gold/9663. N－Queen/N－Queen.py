# 9663. N-Queen
from collections import deque

N = int(input())
answer = 0

stack = deque()  # 배치완료된 퀸들의 가로 위치를 스택에 저장
stack.append([])
while stack:
    queen_list = stack.pop()
    if len(queen_list) == N:
        answer += 1
    else:
        row = len(queen_list)
        for col in range(N):
            valid = True
            for pre_row, pre_col in enumerate(queen_list):
                if pre_col == col or abs(pre_col - col) == row - pre_row:
                    valid = False
                    break
            if valid:
                stack.append(queen_list + [col])
print(answer)
