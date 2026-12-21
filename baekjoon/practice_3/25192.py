# 25192 인사성 밝은 곰곰이
# https://www.acmicpc.net/problem/25192
import sys
input = sys.stdin.readline
cnt = 0
cnts = []
n = int(input())
s = set()
for i in range(n):
    a = input().rstrip()
    if a == "ENTER":
        cnt += len(s)
        s.clear()
    else:
        s.add(a)
cnt += len(s)
print(cnt)
