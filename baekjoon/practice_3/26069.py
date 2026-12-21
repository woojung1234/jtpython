# 26069 붙임성 좋은 총총이
# https://www.acmicpc.net/problem/26069

import sys
input = sys.stdin.readline

n = int(input())
s = {"ChongChong"}
cnt = 0
for i in range(n):
    a, b = map(str, input().split())
    
    if a in s or b in s:
        s.add(a)
        s.add(b)
print(len(s))