# 11866 요세푸스 문제 0
# https://www.acmicpc.net/problem/11866

n, m = map(int, input().split())
from collections import deque
q = deque()

for i in range(n):
    q.append(i+1)
result = []
for i in range(n):
    q.rotate(-m)
    result.append(q.pop())

print("<" + ", ".join(map(str, result)) + ">")