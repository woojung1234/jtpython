# 2292 벌집
# https://www.acmicpc.net/problem/2292

a = int(input())
total = 1
i = 0
if a == 1:
    print(a)
else:
    while a > total:
        total += 6 * i
        i += 1
    print(i)