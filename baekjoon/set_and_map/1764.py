# 1764 듣보잡
# https://www.acmicpc.net/problem/1764

import sys
input = sys.stdin.readline

n, m = map(int,input().split())
lsee = []
for _ in range(n+m):
    lsee.append(input().rstrip())

heard = set(lsee[:n])
seen = set(lsee[n:])

result = heard & seen
print(len(result))
for i in sorted(result):
    print(i)