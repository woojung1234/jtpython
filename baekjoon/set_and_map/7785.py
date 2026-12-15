# 7785 회사에 있는 사람
# https://www.acmicpc.net/problem/7785

import sys
input = sys.stdin.readline

n = int(input())
log = set()
for i in range(n):
    name, status = input().split()
    if status == "enter":
        log.add(name)
    else:
        log.discard(name)

log2 = sorted(log, reverse=True)
for i in log2:
    print(i)
