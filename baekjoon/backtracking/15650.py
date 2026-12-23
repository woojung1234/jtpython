# 15650 N과 M (2)
# https://www.acmicpc.net/problem/15650

n, m = map(int, input().split())
a = []
def solve():
    if len(a) == m:
        print(*a)
        return
    for i in range(1,n+1):
        if not a or i > a[-1]:
            a.append(i)
            solve()
            a.pop()
solve()