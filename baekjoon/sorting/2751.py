# 2751 수 정렬하기 2
# https://www.acmicpc.net/problem/2751

import sys
input = sys.stdin.readline

n = int(input())
num = []
for _ in range(n):
    num.append(int(input()))
num_sort = sorted(num)
print("\n".join(map(str, num_sort)))