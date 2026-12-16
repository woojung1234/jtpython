# 2346 풍선 터뜨리기
# https://www.acmicpc.net/problem/2346

n = int(input())
from collections import deque

bal = list(map(int, input().split()))
q = deque(enumerate(bal, start=1))
result = []
while q:
    idx, move = q.popleft()
    result.append(idx)
    if move >= 0:
        q.rotate(-(move-1))
    else:
        q.rotate(-move)
print(*result)