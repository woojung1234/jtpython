# 11651 좌표 정렬하기 2
# https://www.acmicpc.net/problem/11651

import sys
input = sys.stdin.readline

n = int(input())
dots = []
for i in range(n):
    dot = list(map(int, input().split()))
    dots.append(dot)
dots.sort(key = lambda d: (d[1], d[0])) 

for x, y in dots:
    print(x, y)