# 15649 N과 M (1)
# https://www.acmicpc.net/problem/15649
n, m = map(int, input().split())
a = []
def solve():
    if len(a) == m:
        print(*a)
        return
    for i in range(1, n+1):
        if i not in a:
            a.append(i)
            solve()
            a.pop()
solve()


    