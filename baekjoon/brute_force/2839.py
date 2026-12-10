# 2839 설탕 배달
# https://www.acmicpc.net/problem/2839

n = int(input())
xy = []
for x in range(n//5 + 1):
    for y in range(n//3 + 1):
        if (5*x + 3*y) == n:
            xy.append(x+y)
if len(xy) > 0:
    print(min(xy))
else:
    print(-1)