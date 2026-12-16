# 24511 queuestack
# https://www.acmicpc.net/problem/24511

from collections import deque
q = deque()
import sys
input = sys.stdin.readline

n = int(input())
a = list(input().split())
b = list(input().split())
m = int(input())
c = list(input().split())

for i in range(n):
    if a[i] == "0":
        q.append(b[i])
result = []
for i in range(m):
    q.appendleft(c[i])
    result.append(q.pop())

print(*result)