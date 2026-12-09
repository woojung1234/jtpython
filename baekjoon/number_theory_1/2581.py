# 2581 소수
# https://www.acmicpc.net/problem/2581

n = int(input())
m = int(input())
only = []
for i in range(n, m+1):
    fact = []
    for j in range(1, i+1):
        if i % j == 0:
            fact.append(j)
    if len(fact) == 2:
        only.append(i)
if len(only) == 0:
    print(-1)
else:
    print(sum(only))
    print(min(only))