# 1620 나는야 포켓몬 마스터 이다솜
# https://www.acmicpc.net/problem/1620

import sys
input = sys.stdin.readline
n, m = map(int, input().split())
poket = []
result = []
num_of = {}
for i in range(n):
    poketmon = input().rstrip()
    poket.append(poketmon)
    num_of[poketmon] = i + 1
for i in range(m):
    quest = input().rstrip()
    result.append(quest)

for i in range(m):
    if result[i].isdigit():
        print(poket[int(result[i]) - 1])
    else:
        print(num_of[result[i]])