# 17103 골드바흐 파티션
# https://www.acmicpc.net/problem/17103

MAX = 1000000
is_prime = [True] * (MAX + 1)
is_prime[0] = is_prime[1] = False

i = 2
while i * i <= MAX:
    if is_prime[i]:
        for j in range(i*i, MAX+1, i):
            is_prime[j] = False
    i += 1

import sys
input = sys.stdin.readline

n = int(input())
num = []
for _ in range(n):
    num.append(int(input()))
for i in num:
    cnt = 0
    for j in range(2, i // 2 + 1):
        if is_prime[j] and is_prime[i - j]:
            cnt += 1
    print(cnt)

