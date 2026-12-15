# 10773 제로
# https://www.acmicpc.net/problem/10773

import sys
input = sys.stdin.readline

k = int(input())
stack = []
for i in range(k):
    a = int(input())
    if a != 0:
        stack.append(a)
    else:
        stack.pop()
result = 0
for i in stack:
    result += i
print(result)