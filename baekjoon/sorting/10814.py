# 10814 나이순 정렬
# https://www.acmicpc.net/problem/10814

import sys
input = sys.stdin.readline

n = int(input())

people = []
for _ in range(n):
    age, name = input().split()
    people.append((int(age), name))

people.sort(key = lambda p: p[0])
for p in people:
    print(*p)