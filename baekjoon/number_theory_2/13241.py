# 13241 최소공배수
# https://www.acmicpc.net/problem/13241

a, b = map(int, input().split())
if a == 1 or b == 1:
    print(a*b)
else:
    for i in range(1, max(a,b) + 1):
        if min(a,b) * i % max(a,b) == 0:
            print(min(a,b) * i)
            break