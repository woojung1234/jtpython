# 1929 소수 구하기
# https://www.acmicpc.net/problem/1929

import sys
input = sys.stdin.readline

n, m = map(int, input().split())

def is_prime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True

for i in range(n,m+1):
    if is_prime(i) == True:
        print(i)