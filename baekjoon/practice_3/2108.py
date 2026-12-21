# 2108 통계학
# https://www.acmicpc.net/problem/2108
import statistics
import sys
input = sys.stdin.readline
n = int(input())
l = []
for i in range(n):
    l.append(int(input()))

if n == 1:
    print(l[0])
    print(l[0])
    print(l[0])
    print(0)
else:
    a = round(sum(l)/n)
    l.sort()
    b = l[n//2]
    c2 = sorted(statistics.multimode(l))
    if len(c2) > 1:
        c = c2[1]
    else:
        c = c2[0]
    d = max(l) - min(l)

    print(a)
    print(b)
    print(c)
    print(d)