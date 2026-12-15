# 10815 숫자 카드
# https://www.acmicpc.net/problem/10815

import sys
input = sys.stdin.readline

n = int(input())
set_a = set(map(int, input().split()))
m = int(input())
b = list(map(int, input().split()))
result = []
for i in b:
    if i in set_a:
        result.append(1)
    else:
        result.append(0)

print(*result)