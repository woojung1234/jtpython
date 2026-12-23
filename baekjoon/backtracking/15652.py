# 15652 N과 M (4)
# https://www.acmicpc.net/problem/15652

n, m = map(int, input().split())
a = []

def solve(start):
    if len(a) == m:
        print(*a)
        return
    for i in range(start, n+1):
        a.append(i)
        solve(i)
        a.pop()
solve(1)