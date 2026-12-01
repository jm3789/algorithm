# 1644. 소수의 연속합
# 에라토스테네스의 체
# 투포인터

N = int(input())

sosu = [True for _ in range(N+1)]
sosu[0] = False
sosu[1] = False

for i in range(2, int(N**0.5)+1):
    num = i
    if sosu[num] is False: continue
    num *= num
    while num < N+1:
        sosu[num] = False
        num += i

sosus = []
for i in range(len(sosu)):
    if sosu[i] is True:
        sosus.append(i)

# print(sosus)

left = 0
right = 0
total = 0
answer = 0

while right < len(sosus):
    total += sosus[right]
    while total > N:
        total -= sosus[left]
        left += 1
    if total == N:
        answer += 1
    right += 1

print(answer)