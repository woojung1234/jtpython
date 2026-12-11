# 11650 좌표 정렬하기
# https://www.acmicpc.net/problem/11650

import sys
input = sys.stdin.readline

n = int(input())
dots = []
for i in range(n):
    dot = list(map(int, input().split()))
    dots.append(dot)

sr = sorted(dots)
for i in sr:
    print(*i)