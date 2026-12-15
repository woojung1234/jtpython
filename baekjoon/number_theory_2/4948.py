# 4948 베르트랑 공준
# https://www.acmicpc.net/problem/4948

import sys
input = sys.stdin.readline
test = []
MAX = 2 * 123456
is_prime = [True] * (MAX + 1)
is_prime[0] = is_prime[1] = False
i = 2
while i * i <= MAX:
    if is_prime[i]:
        for j in range(i*i, MAX + 1, i):
            is_prime[j] = False
    i += 1

while True:
    a = int(input())
    if a == 0:
        break
    else:
        test.append(a)

for i in test:
    cnt = 0
    for j in range(i+1, 2*i + 1):
        if is_prime[j] == True:
            cnt += 1
    print(cnt)