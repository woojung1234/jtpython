# 2164 카드2
# https://www.acmicpc.net/problem/2164

n = int(input())
from collections import deque
q = deque()
for i in range(n):
    q.append(i+1)

while len(q) > 1:
    q.popleft()
    q.rotate(-1)

print(*q)