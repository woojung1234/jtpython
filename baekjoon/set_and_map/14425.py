# 14425 문자열 집합
# https://www.acmicpc.net/problem/14425

import sys
input = sys.stdin.readline

n, m = map(int, input().split())
set_s = set()

for _ in range(n):
    set_s.add(input().rstrip())

cnt = 0
for _ in range(m):
    if input().rstrip() in set_s:
        cnt += 1

print(cnt)