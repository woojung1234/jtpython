# 18870 좌표 압축
# https://www.acmicpc.net/problem/18870

import sys
input = sys.stdin.readline

n = int(input())
num = list(map(int, input().split()))
num_sr = set(num)
num_sr = sorted(num_sr)

num_dict = {}
for i in range(len(num_sr)):
    num_dict[num_sr[i]] = i
result = []
for i in num:
    result.append(num_dict[i])
print(*result)
