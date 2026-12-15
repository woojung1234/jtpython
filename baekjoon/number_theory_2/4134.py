# 4134 다음 소수
# https://www.acmicpc.net/problem/4134

import sys
input = sys.stdin.readline

def is_prime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True

n = int(input())
num = []
result =[]
for i in range(n):
    a = int(input())
    while not is_prime(a):
        a += 1
    print(a)
