# 27433 팩토리얼 2
# https://www.acmicpc.net/problem/27433

n = int(input())
i = 1
result = 1
if n == 0:
    result = 1
else:
    while i < n+1:
        result *= i
        i += 1
print(result)